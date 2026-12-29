# Repositories
A repository will contain a `repo` table and a `mods` table, which define the metadata for the repo, and a list of mod tables.

# `repo`

```toml
[repo]
name = "exampleRepo"
mode = "normal"
```

The `name` key indicates the default name for the repository. This is not enforced, however when adding a repo without a specified name, this will be the default name for the repo.

The `mode` key indicates how the repo will be treated. Most repos should have this set to `"normal"`. In the future, this will be able to be set to `"api"`, which allows for API calls to be used instead of fetching resources from a server.

# `mods`
```toml
[mods.example]
desc = "Example mod, which does not actually exist."
version = "1.0.0"
archive = "https://example.com/exampleMod/archive"
[mods.example.prebuilt]
fabric = "https://example.com/exampleMod/prebuilt/fabric"
neoforge = "https://example.com/exampleMod/prebuilt/neoforge"
lexforge = "https://example.com/exampleMod/prebuilt/lexforge"
quilt = "https://example.com/exampleMod/prebuilt/quilt"
```
The `desc` of a mod is primarily information for the end user, used to describe what the mod does. It should be informative and concise.

The `version` of a mod should be changed when your mod is updated. It should follow [Semantic Versioning](https://semver.org), as an implementation of SemVer is used to compare versions. (although, there may be any number of core versions; 1.0.0.0 is just as valid as 1.0.0).

If a mod can be downloaded from a source code archive, a link to the archive should be placed in `archive`.

If a mod has prebuilt releases, those should be placed in `prebuilt`, with a key per modloader. It is recommended to use `fabric`, `neoforge`, `lexforge`, `quilt`, or `other` for modloader identifiers.

Additionally, mods may have build overrides, where the repository controls how the mod is built, rather than the mod.

```toml
[mods.example]
desc = "Example mod"
version = "1.0.0"
[mods.example.build]
system = "gradle"
[mods.example.build.loaders.fabric]
artifacts = "build/mods/*-fabric-*.jar"
```

This is particularly useful for mods which do not possess a [mcpk.toml](docs/MCPK.md), but have special build requirements, in which case a repository maintainer may override the build instructions for a package.