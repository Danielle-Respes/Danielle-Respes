# Updating the portfolio

Edit [portfolio.json](portfolio.json) on main once. All entries are public, including those with featured set to false. Keep private and workplace information out of this file.

* **Upcoming** — Add an upcoming entry with a title, summary, status and featured boolean. Set featured to true to show a preview on the site.
* **Completed hunts** — Move the entry from upcoming to projects. Copy a completed project's structure. Use the exact repository name and paths relative to its main branch. Keep the score in summary. Put the original completion in the first status string and add guided practice as another string. Omit report, image and alt if unavailable. Use the title format “Name — Topic”.
* **Lab** — Update progress, date and status together. Keep reference designs distinct from verified results.
* **Certifications** — List earned credentials only. This updates the profile headline and site footer. Review individual badges, detailed credential dates and biography separately.

GitHub Actions runs render.py on main and commits README.md if needed. Keep the current section headings and table headers. Maintain earlier projects, biography and non-hunt profile entries separately. Do not remove a published hunt from the shared list unless you want to remove it from the recent table.

[The website](https://danielle-respes.github.io/) reads this public file on page load. The website displays featured entries in list order. A cached version may appear briefly. Without JavaScript or if both GitHub endpoints fail, visitors see the static snapshot in index.html. Refresh that snapshot separately for major changes or removals.

Check [Actions](https://github.com/Danielle-Respes/Danielle-Respes/actions/workflows/portfolio.yml) and the live pages after publishing. To recover, revert the data change or fix JSON syntax and rerun the workflow. To test locally, run python3 render.py and inspect git diff README.md before committing.
