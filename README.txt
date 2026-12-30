CLOUD AI EDGE WEBSITE

public/   Upload everything inside this folder to your web root (public_html on cPanel).
          Turn on "show hidden files" so that .htaccess is copied too.

To add social links or customer feedback, or to change your email, phone or city: edit the top of content.py, then run
  python3 build.py
and upload public/ again. No packages are needed.

After it is live:
1. Turn on HTTPS (free SSL) at your host before uploading, because .htaccess redirects to https.
2. Add cloudaiedge.in in Google Search Console and submit https://cloudaiedge.in/sitemap.xml
