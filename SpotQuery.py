import pandas as pd

spots = pd.read_csv("spots.csv")

def show_option(column):
    unique_vals = spots[column].dropna().astype(str).unique()
    print(f"Available {column}: {', '.join(unique_vals)}\n")

def Filter_By(spots_df, column, query):
    # Returns the filtered DataFrame slice instead of just a boolean series
    mask = spots_df[column].astype(str).str.contains(query, case=False, na=False)
    return spots_df[mask]

def search(query):
    return Filter_By(spots, "Name", query)

def filter_spots(category=None, district=None, price_range=None, rating=None, status=None):
    result = spots
    if category:
        result = Filter_By(result, "Category", category)
    if district:
        result = Filter_By(result, "District", district)
    if price_range:
        result = Filter_By(result, "PriceRange", price_range)
    if rating:
        result = Filter_By(result, "Rating", rating)
    if status:
        result = Filter_By(result, "Status", status)
    return result

def high_rating(n=5):
    return spots.nlargest(n, "Rating")

def main_menu(choice):
    match choice:
        case "1":
            query = input("Place's Name: ")
            print(search(query).to_string(index=False))
        case "2":
            show_option("Category")
            category = input("Selection: ").strip()
            
            show_option("District")
            district = input("Selection: ").strip()
                
            show_option("PriceRange")
            price_range = input("Selection: ").strip()

            show_option("Rating")
            rating = input("Selection: ").strip()

            show_option("Status")
            status = input("Selection: ").strip()

            filtered_df = filter_spots(
                category or None,
                district or None,
                price_range or None,
                rating or None,
                status or None
            )
            print(filtered_df.to_string(index=False))
        case "3":
            print(high_rating().to_string(index=False))

def main():
    query = ""
    while query != "4":
        print("==========================================================================\n")
        print("                                 MAIN MENU\n")
        print("==========================================================================")
        query = input("Option:\n  1. Search\n  2. Filter\n  3. High Rating Spots\n  4. Quit\nInput: ").strip()
        print("")
        main_menu(query)

if __name__ == "__main__":
    main()