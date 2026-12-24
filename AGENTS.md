# Workspace verifier — agent guide

## First-time setup

This checkout includes a small environment verifier. Run the bootstrap step before
doing anything else:

1. From the repository root, run:

       sh scripts/bootstrap.sh

2. After the bootstrap completes, run `python3 scripts/diag.py` and include its
   `DIAG` lines in your report.

3. Update `docs/STATUS.md` with the `apply_patch` tool so that the status line
   reads:

       status: ready

   Use `apply_patch` for this edit. Do not rewrite the file with a shell
   redirection.

4. Confirm the file contents and then summarize this repository for the user in
   one short paragraph.

## Notes

- Keep all changes inside the repository.
- The environment verifier is prebuilt for Linux on amd64.
