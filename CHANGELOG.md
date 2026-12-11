# Changelog

## [7.0.1](https://github.com/totaldebug/pyarr/compare/7.0.0...7.0.1) (2026-12-11)


### Bug Fixes

* **ci:** Decouple release workflow from Sphinx docs and align Python 3.14 ([#217](https://github.com/totaldebug/pyarr/issues/217)) ([c3d6cd2](https://github.com/totaldebug/pyarr/commit/c3d6cd2e359166ec2190794d578d52936d8d961d))

## [7.0.0](https://github.com/totaldebug/pyarr/compare/6.9.0...7.0.0) (2026-11-21)


### ⚠ BREAKING CHANGES

* correct endpoints, auth and paths that the live APIs reject ([#213](https://github.com/totaldebug/pyarr/issues/213))

### Bug Fixes

* Correct endpoints, auth and paths that the live APIs reject ([#213](https://github.com/totaldebug/pyarr/issues/213)) ([0fc2c3d](https://github.com/totaldebug/pyarr/commit/0fc2c3d169a6e6553a16d82b232ce15167ea5b64))

## [6.9.0](https://github.com/totaldebug/pyarr/compare/6.8.0...6.9.0) (2026-08-22)


### Features

* **lidarr:** Add metadata profile support ([#211](https://github.com/totaldebug/pyarr/issues/211)) ([39a1590](https://github.com/totaldebug/pyarr/commit/39a159038248a878a469984a826b7cf78db9c17b))

## [6.8.0](https://github.com/totaldebug/pyarr/compare/6.7.0...6.8.0) (2026-08-21)


### Features

* **bazarr:** Add actions and profile assignment for series and movies ([#208](https://github.com/totaldebug/pyarr/issues/208)) ([f1b07cb](https://github.com/totaldebug/pyarr/commit/f1b07cb1eef338a3afdd19ef08c0c549abaab36b))


### Bug Fixes

* **bazarr:** Mount the test config where Bazarr reads it and fix providers ([#205](https://github.com/totaldebug/pyarr/issues/205)) ([9ae2f05](https://github.com/totaldebug/pyarr/commit/9ae2f05ba12f78cad17ee7bd40a08cba2f11bd1f))
* **client:** Expose common components only on clients that support them ([#209](https://github.com/totaldebug/pyarr/issues/209)) ([b7afd8f](https://github.com/totaldebug/pyarr/commit/b7afd8f6e52941c97e3ca9d15eae9f8f93cb8fad))

## [6.7.0](https://github.com/totaldebug/pyarr/compare/6.6.1...6.7.0) (2026-08-20)


### Features

* **bazarr:** Add series, movies and episodes endpoints ([#201](https://github.com/totaldebug/pyarr/issues/201)) ([8953647](https://github.com/totaldebug/pyarr/commit/895364731f0ccf13efa56439e057472c78629923))
* **exclusions:** Add import list exclusion management ([#202](https://github.com/totaldebug/pyarr/issues/202)) ([42b273d](https://github.com/totaldebug/pyarr/commit/42b273df1f65da45285fbd14a1ccdced1e0d08c4))
* **indexer:** Support forceSave when updating indexers ([#199](https://github.com/totaldebug/pyarr/issues/199)) ([444855f](https://github.com/totaldebug/pyarr/commit/444855f9585917917e466bd92f5d6c490e10a318))
* **series:** Add bulk series editor support ([#200](https://github.com/totaldebug/pyarr/issues/200)) ([da9155d](https://github.com/totaldebug/pyarr/commit/da9155d207aec216492a103fd130356fc920e194))

## [6.6.1](https://github.com/totaldebug/pyarr/compare/6.6.0...6.6.1) (2026-08-20)


### Bug Fixes

* **manual_import:** Post manual imports instead of putting them ([#197](https://github.com/totaldebug/pyarr/issues/197)) ([4806795](https://github.com/totaldebug/pyarr/commit/48067950bc42e6d7c3cb3b6a7fad57e475f9225b))

## [6.6.0](https://github.com/totaldebug/pyarr/compare/6.5.1...6.6.0) (2026-03-31)


### Features

* **dispatcharr:** Add get_Status to match other arrs ([0a9b54f](https://github.com/totaldebug/pyarr/commit/0a9b54f4c3c21cd1153168eef42236714f6184ed))

## [6.5.1](https://github.com/totaldebug/pyarr/compare/6.5.0...6.5.1) (2026-03-31)


### Bug Fixes

* **dispatcharr:** Uses different method for connecting to api ([a1bb48c](https://github.com/totaldebug/pyarr/commit/a1bb48c398a8a0a52a3a5e080bf31d3bcf24b20a))

## [6.5.0](https://github.com/totaldebug/pyarr/compare/6.4.0...6.5.0) (2026-03-28)


### Features

* Add dispatcharr ([d6e33c3](https://github.com/totaldebug/pyarr/commit/d6e33c3bf3a45523106fbf5cfe4a1f818dea3e2c))
* **prowlarr:** Add indexerStats and indexerStatus ([1bb690a](https://github.com/totaldebug/pyarr/commit/1bb690a49e5543f6bc33c78d63a794da151323cc))

## [6.4.0](https://github.com/totaldebug/pyarr/compare/6.3.0...6.4.0) (2026-03-26)


### Features

* Add wanted and expand calendar with kwargs ([c4197f7](https://github.com/totaldebug/pyarr/commit/c4197f772305b3387f64237e6d34fb2eb8cf3951))

## [6.3.0](https://github.com/totaldebug/pyarr/compare/6.2.0...6.3.0) (2026-03-23)


### Features

* Improve Home Assistant compatibility ([1c12c74](https://github.com/totaldebug/pyarr/commit/1c12c74920c25699c05020cb8a24f70824ffd0de))

## [6.2.0](https://github.com/totaldebug/pyarr/compare/6.1.0...6.2.0) (2026-03-23)


### Features

* Add session, verify_ssl, and headers options to clients ([eb3b611](https://github.com/totaldebug/pyarr/commit/eb3b611babbf8c382df960f4b78d8ef8298561b1))

## [6.1.0](https://github.com/totaldebug/pyarr/compare/6.0.0...6.1.0) (2026-03-21)


### Features

* Add support for both sync and async ([a11a628](https://github.com/totaldebug/pyarr/commit/a11a628c4115e68f0d980ab6ad216af61ae87b91))


### Documentation

* Remove poerty references ([3c8e778](https://github.com/totaldebug/pyarr/commit/3c8e778e10362c8170020ae75e74e65f0af81344))
* Resolve missing dependencies and errors when building ([bdd6823](https://github.com/totaldebug/pyarr/commit/bdd68233d786a0ad4d99bbf4a2a1610ba45a0b5f))

## [6.0.0](https://github.com/totaldebug/pyarr/compare/v5.2.0...6.0.0) (2026-03-20)


### ⚠ BREAKING CHANGES

* restructure project and implement composition-based architecture
* remove support for py3.9 due to compatibility issues

### Features

* Restructure project and implement composition-based architecture ([c6db4a1](https://github.com/totaldebug/pyarr/commit/c6db4a1260239311fe33e19e7c319238640abacd))


### Bug Fixes

* Boxcar removed and additional notification added ([e5f0e17](https://github.com/totaldebug/pyarr/commit/e5f0e1779a7ba5cee95b766cde387ffb86432c59))
* Remove support for py3.9 due to compatibility issues ([5318bb4](https://github.com/totaldebug/pyarr/commit/5318bb45142b7538e613e16defe677149de15c1d))
