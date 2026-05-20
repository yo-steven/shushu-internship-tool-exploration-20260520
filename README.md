# shushu-internship-tool-exploration-20260520

This repo is a learning experiment by Steven Li based on [LiuMengxuan04/shushu-internship-tool](https://github.com/LiuMengxuan04/shushu-internship-tool).

It is not affiliated with the original project. It records one day's experiment with the codebase.

## What's different from upstream

- Added `pytest.ini` at the project root with `testpaths` set to include `tests tests/fixtures/tiny_ai_project/tests`.
- Added `tests/test_discoverability.py` that runs `pytest --collect-only` and asserts that the fixture test file `test_smoke` is collected.

Total: 2 files added, ~10 lines of code.

## Status

This repo is not maintained. Issues filed here will not be addressed. If you want the maintained version of the project, use [the upstream repo](https://github.com/LiuMengxuan04/shushu-internship-tool).

If something here is useful, port it upstream yourself or open an issue on the upstream repo with a link to this work.



## License

The original LICENSE file is preserved verbatim in this repository.

## Upstream attribution

Original project: LiuMengxuan04/shushu-internship-tool
Upstream commit at fork time: a86f6260e2e6780a132e9084c138e408b6e602ce
