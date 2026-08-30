from flask import Flask, render_template, request

from SpotQuery import filter_spots, high_rating, search, spots

app = Flask(__name__)


def unique_options(column):
    return sorted(spots[column].dropna().astype(str).unique())


def table_data(frame):
    if frame is None or frame.empty:
        return [], []
    return list(frame.columns), frame.to_dict(orient="records")


@app.route("/")
def home():
    return render_template("home.html")


@app.route("/search")
def search_page():
    query = request.args.get("q", "").strip()
    columns, rows = table_data(search(query) if query else None)
    return render_template("search.html", query=query, columns=columns, rows=rows)


@app.route("/filter")
def filter_page():
    category = request.args.get("category", "").strip() or None
    district = request.args.get("district", "").strip() or None
    price_range = request.args.get("price_range", "").strip() or None
    rating = request.args.get("rating", "").strip() or None
    status = request.args.get("status", "").strip() or None

    submitted = any([category, district, price_range, rating, status])
    columns, rows = table_data(
        filter_spots(category, district, price_range, rating, status) if submitted else None
    )
    return render_template(
        "filter.html",
        categories=unique_options("Category"),
        districts=unique_options("District"),
        prices=unique_options("PriceRange"),
        ratings=unique_options("Rating"),
        statuses=unique_options("Status"),
        selected={
            "category": category or "",
            "district": district or "",
            "price_range": price_range or "",
            "rating": rating or "",
            "status": status or "",
        },
        columns=columns,
        rows=rows,
        submitted=submitted,
    )


@app.route("/top")
def top_page():
    columns, rows = table_data(high_rating())
    return render_template("top_rating.html", columns=columns, rows=rows)


if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=5000)
