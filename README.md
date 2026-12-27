# [Jesse Florig](https://jesseflorig.com)

A static site designed to be a minimal & responsive landing page for hosting my resume and aggregating my online portfolio.

## Technologies

 - [Zeit Now](https://zeit.co/)
 - [HTML5](http://www.w3.org/TR/html5/)
 - [CSS](http://www.w3.org/Style/CSS/current-work)
 - [Google Font API](https://fonts.google.com/)

The page uses static HTML and CSS for layout. Navigation works without JavaScript. The only JavaScript on the page is for Google Analytics.

*See [my GitHub account](https://github.com/jesseflorig) for more projects.*


## Project checks

Run `python3 -B -m unittest` from the repository root. The scripts in
`checks/` verify a single candidate against its original SHA-256 and byte
count. Each prints the candidate SHA-256 on success.

| Script | Target | Additional arguments |
| --- | --- | --- |
| `checks/gradient.py` | `style.css` | None |
| `checks/reduced_motion.py` | `style.css` | None |
| `checks/source_link.py` | `index.html` | Previous and expected repository URLs |
| `checks/resume_label.py` | `index.html` | Expected local PDF filename |

For a link edit, approve only the exact anchor replacement and pin linked
assets separately. Check keyboard access, rendered layout and contrast in a
browser before merging. The script checks alone cannot establish accessibility.
