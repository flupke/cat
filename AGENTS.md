# Pepper

Use English. Use local jj with plain imperative commit subjects. Keep jj local with no remotes.

## Work queue

1. Read `tickets/todo/NNN/ticket.md` for the requested three-digit ticket number. If the user asks for the next task, pick the lowest number in [todo](tickets/todo/).
2. Store each ticket's reference files beside `ticket.md`. Link them by filename so the links survive the move.
3. Check the acceptance criteria in Blender. Add a short verification result and link the proofs in `ticket.md`.
4. Move the entire folder to `tickets/done/NNN/`, keeping the number and all files together.
5. Commit the changes locally with jj, including the ticket, references and proofs. Only declare the ticket done after `jj status` confirms the working copy is clean.

## Blender

- Edit [src/Pepper.blend](src/Pepper.blend) for the character and [src/Pepper-reel.blend](src/Pepper-reel.blend) for the separate demo reel. The reel contains its own copy of the character.
- Keep the rig understandable in Blender. Use tickets for issues and review evidence. Avoid separate handoff documents.
- Work live in the user's Blender window through Blender MCP. Make character edits directly in `src/Pepper.blend` and save from that session so the user can see changes as you go.
- Keep one writer per Blender file. Never replace the open file on disk from a background process. Check for unsaved work before switching files and preserve it.
- Use background Blender for rendering and read-only verification of saved files. If live editing is blocked, explain the blocker and ask before switching to an offline editing workflow.
- Inspect renders across the affected poses and reopen the saved file to verify it. Keep draft videos and intermediate renders under `renders/`. Leave Blender backups out of jj.

## Completion

- Prove what changed with relevant high-quality 1080p videos. Choose views that show the affected behavior clearly. When rendering the reel, use the updated character.
- Review the videos and store all final proofs beside `ticket.md`. Share each video’s absolute path in chat after moving the ticket to done.
