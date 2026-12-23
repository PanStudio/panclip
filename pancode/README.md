# PanClip Agent Plugin

This directory is PanClip's Agent Plugin. It declares one MCP server, started as
`uvx --from panclip==2.0.2 panclip`, and holds no code. `mcp.json` carries PanCode's
policy fields; `.mcp.json` declares the same server for Claude Code and Codex.

## Install in PanCode

From a checkout of this repository:

```bash
pancode hub install <checkout>/pancode --user
pancode mcp trust panclip             # approves the launch
pancode mcp trust panclip --surface   # approves the tools it serves
```

`clip_search`, `clip_list` and `clip_stats` are classed `read`. `clip_add` and
`clip_remove` change the clip store, so they are classed `execute`.

The first launch downloads the package and its dependencies, LanceDB and PyArrow
among them, so it needs network access and can take a minute. Run
`uvx --from panclip==2.0.2 panclip --help` once to do that ahead of time.

## Claude Code and Codex

See the [main README](https://github.com/panmorphic/panclip#install). Codex installs the
repository root, whose `.codex-plugin/plugin.json` points at the server declared here.
