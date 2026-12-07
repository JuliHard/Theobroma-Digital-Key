# Theobroma identification key

An illustrated, interactive website for identifying *Theobroma* (including *Herrania*), built from the key in:

> Colli-Silva, M., J.E. Richardson, A.M. Bossa-Castro et al. 2024. Phylogenetic evidence reshapes the taxonomy of Cacao and its allies (*Theobroma* and *Herrania*; Malvaceae, Byttnerioideae). *Brittonia*. https://doi.org/10.1007/s12228-024-09783-1 (CC BY 4.0)

## What's in the site (`docs/`)
- `key.html` – the published dichotomous key, one couplet at a time (or the whole key), with photos and links to character definitions
- `multi.html` – a multi-access (pick-any-character) key derived from the couplets
- `characters.html` – every character and state, with drawings and photos
- `groups/` – one page per section/subsection, with its diagnosis, path through the key and species
- `species/` – one page for each of the 40 species, linking back to the key
- `about.html` – sources and photo credits

Photos are hotlinked from iNaturalist (openly licensed, mostly CC BY-NC); nothing to upload.

## Publish on GitHub Pages
1. Create a repository and push this folder (`docs/`, `build/`, `README.md`).
2. In the repository: **Settings → Pages → Build and deployment → Source: Deploy from a branch**, branch `main`, folder `/docs`.
3. The site appears at `https://<username>.github.io/<repository>/`.

To put it inside an existing site instead (e.g. `julihard.github.io/theobroma/`), copy the contents of `docs/` into a `theobroma/` folder of that repository. All links are relative.

## Editing
Content lives in `build/data.py` (key, groups, species), `build/photos.py` (photos and credits) and `build/svgs.py` (drawings). After editing run:

    cd build && python3 build.py

which regenerates `docs/`. No dependencies beyond Python 3.
