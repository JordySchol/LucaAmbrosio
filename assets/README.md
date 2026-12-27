# Website assets

This is the main folder for adding or replacing photographs, graphics and downloadable documents on Luca Ambrosio's website.

## Where to put a new image

| Folder | Website section |
| --- | --- |
| [images/home/](images/home/) | Homepage hero portraits and homepage carousel |
| [images/about/](images/about/) | About profile, international experiences, personal stories and closing image |
| [images/clinical/](images/clinical/) | Clinical page portrait, hospital and clinical photographs |
| [images/research/](images/research/) | Research project illustrations and diagrams |
| [images/societies/](images/societies/) | Scientific society logos |
| [images/friends/](images/friends/) | About page mentors, colleagues and collaborators; replace the named portrait placeholders. |
| [images/shared/](images/shared/) | Photographs intentionally used on more than one page |
| [originals/](originals/) | Full-resolution source photographs, organized into conferences, portraits, teams and travel. Not automatically displayed on the site. |
| [documents/](documents/) | Downloadable CVs, one per language |
| [data/](data/) | Editable website content, including the About stories list |

If a future Contact or Publications section needs a photograph, create `images/contact/` or `images/publications/` using the same conventions.

## Current images and their purpose

| Image | Used for |
| --- | --- |
| [luca-poster-presentation.webp](images/home/luca-poster-presentation.webp) | Homepage hero and poster-board carousel slide |
| [luca-conference-portrait.jpg](images/home/luca-conference-portrait.jpg) | Alternate homepage hero portrait |
| [japan-research-team.webp](images/home/japan-research-team.webp) | Homepage Japan collaboration slide |
| [luca-profile-portrait.webp](images/about/luca-profile-portrait.webp) | About profile picture |
| [japan-pagoda.webp](images/about/japan-pagoda.webp) | Isehara panel and Japan story |
| [rome-mount-fuji.webp](images/about/rome-mount-fuji.webp) | About closing landscape |
| [luca-clinical-portrait.png](images/clinical/luca-clinical-portrait.png) | Clinical introduction |
| [campus-bio-medico-hospital.webp](images/clinical/campus-bio-medico-hospital.webp) | Hospital panel |
| [project-illustrations.webp](images/research/project-illustrations.webp) | Research project artwork (a CSS sprite, not a single project photograph) |
| [issls-prize-2024.webp](images/shared/issls-prize-2024.webp) | Homepage award slide and About story |
| [lakeside-friends.webp](images/shared/lakeside-friends.webp) | Homepage and About stories |
| [luca-candid-portrait.webp](images/home/luca-candid-portrait.webp) | Alternate homepage portrait |
| [spineweek-2023-presentation.webp](images/home/spineweek-2023-presentation.webp) | Homepage speaking carousel |
| [issls-2024-presentation.webp](images/home/issls-2024-presentation.webp) | Homepage speaking carousel |
| [conference-discussion.webp](images/about/conference-discussion.webp) | About scientific dialogue story |
| [spineweek-2023-colleagues.webp](images/about/spineweek-2023-colleagues.webp) | About SpineWeek story |
| [Society logos](images/societies/) | Homepage scientific society links |

## Naming rules

- Use lowercase letters, numbers and hyphens only for the filename stem: `luca-profile-portrait.webp`.
- Describe the subject, rather than using camera names such as `IMG_1234.jpg`.
- For dated photos, use a known year (or date) and event: `2026-ors-poster-presentation.webp`. Do not invent dates.
- Use one extension matching the actual file format. WebP is preferred for new web photographs, SVG or PNG for logos where appropriate. Keep the original full-resolution upload separately when available.
- Use a shared image once and reference it from both pages instead of creating duplicate copies.
- Use short descriptive alternative text and preserve aspect ratios.

## How to add or replace images

**Replacing an existing image:** Upload the replacement to its existing folder using the same filename and format. GitHub Pages will display the new file after deploying, and the page does not need editing. If changing the name or format, update all references.

**Adding a new image:** Upload to the correct folder and edit the corresponding website content. Adding a file alone does not automatically create a new carousel slide or story.

- Homepage hero: edit the image `photos` array in [index.html](../index.html). Paths begin `assets/images/home/`.
- Homepage carousel: copy an existing slide in [index.html](../index.html) and update the photo, alt text, headings, copy and links in both languages. Check carousel navigation and counts.
- About collaborator portraits: replace the appropriately named portrait file in [images/friends/](images/friends/). See that folder's README for the exact filenames.
- About stories: copy an entry in [data/stories.js](data/stories.js), update the `photo` path (relative to `assets/images/`, e.g. `about/2026-rome-story.webp`), and supply matching `en` and `it` arrays. The first string is the heading; subsequent strings are paragraphs.
- Clinical and About page images: use the relevant page's existing image markup and change the `src` path, alt text and dimensions where necessary.
- Society logos: add the logo under `images/societies/` and update the matching link and image in [index.html](../index.html).
- Research illustrations: `project-illustrations.webp` is a sprite used by [site.css](../site.css). Do not replace it with an unrelated single image; update the sprite layout or use a dedicated image for a new project.
- CV: replace the corresponding PDF in [documents/](documents/); retain English and Italian versions.

After committing, wait for GitHub Pages to finish deployment and check both languages on desktop and mobile. All website images already in use were moved without changing their binary contents. Only the legacy clinical image and older CV download URLs are retained in the old `photos/` folder for compatibility; use this assets folder for new uploads.

The additional original uploads are stored in `originals/portraits/` and `originals/conferences/`. The two alternate poster images overlap with existing photographs and the low-light evening selfie is archived rather than displayed. The 2024 ISSLS presentation is displayed using the new higher-resolution version, not both variants.
