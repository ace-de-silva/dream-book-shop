"""
Sample data generator for testing the Dream Book Shop application.

This script generates a CSV file with sample book data for testing purposes.
"""

import pandas as pd
import random
from typing import List


def generate_sample_data(num_records: int = 1000, output_file: str = "books_data.csv") -> None:
    """
    Generate sample book data and save to CSV.

    Args:
        num_records: Number of book records to generate
        output_file: Output CSV filename
    """
    # Sample data pools
    first_names = [
        "John", "Jane", "Alice", "Bob", "Charlie", "Diana", "Edward", "Fiona",
        "George", "Helen", "Isaac", "Julia", "Kevin", "Laura", "Michael", "Nancy",
        "Oliver", "Patricia", "Quinn", "Rachel", "Samuel", "Teresa", "Ulysses", "Victoria"
    ]

    last_names = [
        "Smith", "Johnson", "Williams", "Brown", "Jones", "Garcia", "Miller", "Davis",
        "Rodriguez", "Martinez", "Hernandez", "Lopez", "Wilson", "Anderson", "Thomas",
        "Taylor", "Moore", "Jackson", "Martin", "Lee", "Thompson", "White", "Harris"
    ]

    publishers = [
        "Penguin Random House", "HarperCollins", "Simon & Schuster", "Macmillan",
        "Hachette", "Oxford University Press", "Cambridge University Press",
        "Pearson Education", "McGraw-Hill", "Wiley", "Springer", "Elsevier",
        "Tech Books Inc", "Data Press", "Web Publishers", "Academic Publishing",
        "Modern Books", "Classic Literature Press", "Digital Age Publishing"
    ]

    languages = ["English", "Spanish", "French", "German", "Italian", "Portuguese", "Chinese"]

    title_prefixes = [
        "Introduction to", "Advanced", "Mastering", "The Complete Guide to",
        "Understanding", "Fundamentals of", "The Art of", "Programming in",
        "Data Analysis with", "Machine Learning for", "Web Development using"
    ]

    title_subjects = [
        "Python", "Java", "JavaScript", "Data Science", "Artificial Intelligence",
        "Machine Learning", "Web Development", "Mobile Apps", "Cloud Computing",
        "Cybersecurity", "Blockchain", "DevOps", "Database Design", "Software Architecture",
        "Network Engineering", "Business Analytics", "Digital Marketing", "Project Management"
    ]

    # Generate records
    records = []
    years = list(range(2010, 2024))

    for i in range(num_records):
        # Generate author name
        author = f"{random.choice(first_names)} {random.choice(last_names)}"

        # Occasionally use multiple authors
        if random.random() < 0.2:
            author2 = f"{random.choice(first_names)} {random.choice(last_names)}"
            author = f"{author}, {author2}"

        # Generate title
        if random.random() < 0.7:
            title = f"{random.choice(title_prefixes)} {random.choice(title_subjects)}"
        else:
            title = random.choice(title_subjects)

        # Add edition or version sometimes
        if random.random() < 0.3:
            edition = random.randint(1, 5)
            title = f"{title} - {edition}th Edition"

        # Generate ISBN (or leave empty for some records)
        if random.random() < 0.85:  # 85% have ISBN
            isbn = f"{random.randint(1000000000, 9999999999)}"
        else:
            isbn = ""

        # Generate year (or leave empty for some records)
        if random.random() < 0.95:  # 95% have year
            year = random.choice(years)
        else:
            year = ""

        record = {
            "BNB ID": f"BNB{i+1:06d}",
            "Title": title,
            "Author": author,
            "Publisher": random.choice(publishers),
            "ISBN": isbn,
            "Language": random.choice(languages),
            "Year": year
        }

        records.append(record)

    # Create DataFrame and save to CSV
    df = pd.DataFrame(records)

    # Add some intentional data quality issues for testing
    # Some duplicate authors
    df.loc[random.sample(range(len(df)), min(50, len(df))), 'Author'] = "John Smith"

    # Some popular publishers
    popular_publishers = random.sample(publishers, 3)
    for pub in popular_publishers:
        indices = random.sample(range(len(df)), min(30, len(df)))
        df.loc[indices, 'Publisher'] = pub

    # Save to CSV
    df.to_csv(output_file, index=False)
    print(f"[SUCCESS] Generated {num_records} sample book records")
    print(f"[SUCCESS] Saved to: {output_file}")
    print(f"\nData Summary:")
    print(f"  - Total records: {len(df)}")
    print(f"  - Unique authors: {df['Author'].nunique()}")
    print(f"  - Unique publishers: {df['Publisher'].nunique()}")
    print(f"  - Languages: {', '.join(df['Language'].unique())}")
    print(f"  - Missing ISBNs: {df['ISBN'].eq('').sum()}")
    print(f"  - Missing Years: {df['Year'].eq('').sum()}")


def main():
    """Main entry point for the sample data generator."""
    import argparse

    parser = argparse.ArgumentParser(
        description="Generate sample book data for Dream Book Shop analysis"
    )
    parser.add_argument(
        "-n", "--num-records",
        type=int,
        default=1000,
        help="Number of records to generate (default: 1000)"
    )
    parser.add_argument(
        "-o", "--output",
        type=str,
        default="books_data.csv",
        help="Output filename (default: books_data.csv)"
    )

    args = parser.parse_args()

    print("=" * 60)
    print("DREAM BOOK SHOP - Sample Data Generator")
    print("=" * 60)

    generate_sample_data(args.num_records, args.output)

    print("\n" + "=" * 60)
    print("You can now run the main application with:")
    print("  python main.py")
    print("=" * 60)


if __name__ == "__main__":
    main()
