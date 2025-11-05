# Another CP-Algorithms as a Book Program
> It's ugly *ugly* but serviceable

The font is tiny and the table of contents is cramped so it's not *so*
expensive to print. It should still be readable however.

## Requirements
- `git`
- `python`
- `pandoc`
- `latex` (preferred `texlive-full` or analogous as well as `latexmk`)
- An internet connection to pull stuff
- Font `TeX Gyre Pagella`
- Font `TeX Gyre Heros`
- Font `FiraCode Nerd Font Mono`
- P A T I E N C E
- I may be forgetting something, but I think that's it

## Use

Run the `build.py` script.

If you're rebuilding, cleanup first running the `clean.py` script.

The `cp-algorithms.pdf` file will appear.

## Modifying style

You may modify the generated `latex/index.tex` and recompile that with
`lualatex`, or you can edit `scripts/wrap-index.py` to modify the preamble.

You can include your own team logo by adding a `img_static/team_logo.jpg`.
