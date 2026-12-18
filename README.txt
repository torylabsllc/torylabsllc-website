Tory Labs
Publish the contents of dist at the root of a static host that supports folder index pages. For Firebase, use a separate new project dedicated to Tory Labs. Run firebase deploy --only hosting --project YOUR_NEW_PROJECT_ID from this folder. Connect torylabs.tech in Hosting and apply the DNS records shown by your host.
To add a project, copy a row in projects.json, change its slug, name, category, summary, description, URL, two hex colors and SVG path. Leave URL empty during development. Run python3 build.py and redeploy. Remove obsolete project folders from dist if renaming a slug.
