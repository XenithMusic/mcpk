# MCPK
A `mcpk.toml` may be placed at the root of your mod's source. This allows you to control how the mod is built by mcpk.

```toml
[package]
name = "example"
desc = "An example package"
version = "1.0.0"

[build.loaders.fabric]
artifacts = "./"
[build]
system = "gradle"
```

In package, `name` indicates the expected name of the package. If this differs from the name in the repository, the user may be prompted about it. `desc` indicates a end-user-facing description of the mod. `version` indicates the version of the mod for bookkeeping purposes.

`build.loaders` possesses tables named after modloaders (`fabric`, `neoforge`, `lexforge`, `quilt`), which have `artifacts` keys, which indicate, with a glob expression, where the output .jars should be expected.

`build` may be one of several formats.

# gradle
```toml
[build]
system = "gradle"
min_gradle = "9.0.0" # the minimum working gradle version.
gradlew-path = "./gradlew" # the path to ./gradlew; used as a fallback when the system gradle is old.
```
# gradlew-only
```toml
[build]
system = "gradlew-only"
gradlew-path = "./gradlew" # the path to ./gradlew
```
# make
```toml
[build]
system = "make"
makefile-path = "Makefile" # the path to the makefile
makefile-targets = [] # a list of targets to be passed to make.
```
# cargo
```toml
[build]
system = "cargo"
```