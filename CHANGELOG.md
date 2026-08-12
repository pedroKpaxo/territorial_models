# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Changed

- Open-sourced the project: added `LICENSE` (MIT), `README`, `CONTRIBUTING.md`, CI, and a test suite.
- Fixed missing `email-validator` dependency required by `pydantic.EmailStr` (`pydantic[email]`).
- Cleaned up `pyproject.toml` packaging metadata (removed dead `setuptools` config, added project URLs,
  classifiers, and a `dev` dependency group).

## [0.1.0] - 2026-08-12

### Added

- Initial internal release with Pydantic schemas for Brazilian states, cities, regions, businesses,
  users, articles, events, tourism, roads, links/socials, and Google Places data.
- `dataframe_helpers` for building models from GeoPandas `GeoDataFrame`/`GeoSeries`.
- `utils` helpers for MongoDB projections/aggregation stages and misc utilities.
