# Configuration
Your XDG_DATA_HOME will contain a folder called mcpk. This contains configuration files that allow you to change how mcpk behaves.
# Repositories
Inside repos.toml, you will find a repos table. Each element of this table is a repository reference. Keep the keys concise, as they can be used in package names for directing to specific repositories.

```toml
[repos.mcpk-local]
url = "example.com"
version = 1
```

Each repository contains two keys; url, which points to the url which will serve a [repository](docs/REPOSITORIES.md), and version, which is always 1.