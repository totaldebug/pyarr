from __future__ import annotations

import os
import subprocess

import nox
from nox.sessions import Session


@nox.session(reuse_venv=True)
def format(session: Session) -> None:
    """Run automatic code formatters"""
    session.run("uv", "sync", external=True)
    session.run("uv", "run", "ruff", "format", ".", external=True)
    session.run("uv", "run", "ruff", "check", "--fix", ".", external=True)


@nox.session(reuse_venv=True)
def tests(session: Session) -> None:
    """Run the complete test suite"""
    if os.environ.get("GITHUB_ACTIONS") == "true":
        session.notify("check_sync")
        session.notify("test_types")
        session.notify("test_style")
        session.notify("test_suite")
    else:
        session.notify("docker_test")


@nox.session(reuse_venv=True)
def docker_test(session: Session) -> None:
    """Run the complete test suite"""
    session.notify("check_sync")
    session.notify("test_create_containers")
    session.notify("test_types")
    session.notify("test_style")
    session.notify("test_suite")
    session.notify("test_cleanup_containers")


@nox.session(reuse_venv=True)
def check_sync(session: Session) -> None:
    """Check that the synchronous API is in sync with the asynchronous API"""
    session.run("uv", "sync", external=True)
    session.run("uv", "run", "python3", "scripts/generate_sync.py", external=True)
    # Check if there are any changes in src/pyarr/_sync
    result = subprocess.run(["git", "diff", "--exit-code", "src/pyarr/_sync"], capture_output=True)
    if result.returncode != 0:
        session.error(
            "The synchronous API is out of sync with the asynchronous API. "
            "Please run 'uv run python3 scripts/generate_sync.py' and commit the changes."
        )


def get_project_name() -> str:
    """Get the docker compose project name."""
    try:
        hostname = subprocess.check_output(["hostname"]).strip().decode("utf-8")
        inspect_command = [
            "docker",
            "inspect",
            "--format",
            '{{ index .Config.Labels "com.docker.compose.project" }}',
            hostname,
        ]
        project_name = subprocess.check_output(inspect_command).strip().decode("utf-8")
        if not project_name:
            return "pyarr-integration"
        return project_name
    except (subprocess.CalledProcessError, FileNotFoundError):
        return "pyarr-integration"


@nox.session(reuse_venv=True)
def test_create_containers(session: Session) -> None:
    session.run(
        "uv",
        "run",
        "docker",
        "compose",
        "-f",
        ".ci/docker-compose.yml",
        "pull",
        external=True,
    )
    project_name = get_project_name()

    session.run(
        "uv",
        "run",
        "docker",
        "compose",
        "--project-name",
        project_name,
        "-f",
        ".ci/docker-compose.yml",
        "up",
        "-d",
        external=True,
    )


@nox.session(reuse_venv=True)
def test_cleanup_containers(session: Session) -> None:
    project_name = get_project_name()
    container_filter = f"label=com.docker.compose.project={project_name}"

    # Execute the `docker ps` command and filter the output using grep
    cmd1 = ["docker", "ps", "-a", "-q", "--filter", container_filter]
    output1 = subprocess.run(cmd1, stdout=subprocess.PIPE)

    try:
        hostname = subprocess.check_output(["hostname"]).strip().decode("utf-8")
        cmd2 = ["grep", "-v", hostname]
        output2 = subprocess.run(cmd2, input=output1.stdout, stdout=subprocess.PIPE)
        # Get the container IDs from the output
        container_ids = output2.stdout.decode("utf-8").strip().split()
    except (subprocess.CalledProcessError, FileNotFoundError):
        # If hostname/grep fails, just use all container IDs from output1
        container_ids = output1.stdout.decode("utf-8").strip().split()

    # Kill and remove the containers, cant use docker compose down as that kills
    # the workspace container for devcontainer. this works just as well.
    for container_id in container_ids:
        session.run("docker", "kill", container_id, silent=True, external=True)
        session.run("docker", "rm", container_id, silent=True, external=True)


@nox.session(reuse_venv=True)
def test_suite(session: Session) -> None:
    """Run the Python-based test suite"""
    session.run("uv", "sync", external=True)
    session.run(
        "uv",
        "run",
        "pytest",
        "tests",
        "--showlocals",
        "--reruns",
        "3",
        "--reruns-delay",
        "5",
        "--cov=pyarr",
        "--cov-report",
        "xml",
        "--cov-report",
        "term-missing",
        "-vv",
        external=True,
    )


@nox.session(reuse_venv=True)
def test_types(session: Session) -> None:
    """Check that typing is working as expected"""
    session.run("uv", "sync", external=True)
    session.run("uv", "run", "mypy", "--show-error-codes", "src/pyarr", external=True)


@nox.session(reuse_venv=True)
def test_style(session: Session) -> None:
    """Check that style guidelines are being followed"""
    session.run("uv", "sync", external=True)
    session.run("uv", "run", "ruff", "check", "src/pyarr", external=True)
    session.run("uv", "run", "ruff", "format", "--check", "src/pyarr", external=True)
    session.run("uv", "run", "interrogate", "src/pyarr", external=True)


@nox.session(reuse_venv=True)
def serve_docs(session: Session) -> None:
    """Create local copy of docs for testing"""
    session.run("uv", "sync", "--group", "docs", external=True)
    session.run("uv", "run", "--group", "docs", "sphinx-autobuild", "docs", "build", external=True)


@nox.session(reuse_venv=True)
def build_docs(session: Session) -> None:
    """Create local copy of docs for testing"""
    session.run("uv", "sync", "--group", "docs", external=True)
    session.run("uv", "run", "--group", "docs", "sphinx-build", "-b", "html", "docs", "build", external=True)


@nox.session(reuse_venv=True)
def install_release(session: Session) -> None:
    session.run("npm", "install", "@semantic-release/changelog")
    session.run("npm", "install", "@semantic-release/exec")
    session.run("npm", "install", "@semantic-release/git")
    session.run("npm", "install", "@semantic-release/github")
    session.run("npm", "install", "conventional-changelog-conventionalcommits@7.0.2")
    session.run("npm", "install", "semantic-release-pypi")


@nox.session(reuse_venv=True)
def release(session: Session) -> None:
    """Release a new version of the package"""
    pypi_password = session.posargs[0]
    session.run("uv", "sync", external=True)
    session.notify("install_release")
    session.run("npx", "semantic-release", "--debug")
    session.run("uv", "build", external=True)
    session.run("uv", "publish", "-u", "__token__", "-p", pypi_password, external=True)
