# Cleanup inventory

Baseline: 0d66f486a6c280fd0ff1f812ca920be9bcbf62b4. The tracked initial inventory contained 14 files. The old entry pages and Kiro and session documents referenced the former assets and architecture. The new site is self-contained.

| Removed paths | Reason |
| --- | --- |
| index.html; index_agent.html | Legacy entries and terminal-style interaction replaced by generated routes. |
| .kiro/specs/github-pages-personal-website/.config.kiro; design.md; requirements.md; tasks.md; tasks.meta.json (all in the same directory) | Superseded by the rebuild SDD artifacts. |
| assets/audio/Top Barry - 不停的.mp3; assets/audio/Top Barry - 发迹.mp3; assets/audio/playlist.json | Retired audio experience. |
| assets/svg/Architecture-Diagram-v4.2.svg | Retired legacy illustration. |
| docs/ai-sessions/prompts/v2026-11-25/SPA.txt; docs/ai-sessions/summary/prompt.txt | Superseded session instructions and notes. |

The existing .gitignore is retained and extended for build output. No legacy website asset is retained. The ignored .idea directory is outside the cleanup. Baseline Git history still contains the original files.
