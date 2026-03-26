# create simple HTML report
def create_html(name, capital, category, html_items):
    html_content = f"""
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <title>API Mashup Report</title>
    </head>
    <body>
        <h1>API Mashup Report</h1>
        <p><strong>Country:</strong> {name}</p>
        <p><strong>Capital:</strong> {capital}</p>
        <p><strong>Category:</strong> {category}</p>
        <h2>Results</h2>
        <ul>
            {''.join(html_items)}
        </ul>
    </body>
    </html>
    """

    with open("report.html", "w", encoding="utf-8") as file:
        file.write(html_content)

    print("\nreport.html created")
