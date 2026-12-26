# HoppyBrew has moved

HoppyBrew now lives at **<https://github.com/boroylab/hoppybrew>**, and its
website at <https://hoppybrew.eu/>.

This repository only keeps the old address working for installs from before the
move, once a day:

- **Shared recipes:** a copy of <https://boroylab.github.io/recipes/> at
  <https://hoppybrew.github.io/recipes/>.
- **App image:** `ghcr.io/hoppybrew/hoppybrew` gets the same images as
  `ghcr.io/boroylab/hoppybrew`.

Please [change the image in your compose file](https://github.com/boroylab/hoppybrew/blob/main/documents/guides/UPGRADE_AND_ROLLBACK.md#the-image-has-moved)
when you have a minute. These copies will stop one day.

For whoever looks after this: never create a repository called `hoppybrew` or
`recipes` in this organisation, because that ends GitHub's redirects to the new
address. Do not set a custom domain here: installed versions refuse redirects
when they fetch the recipes.
