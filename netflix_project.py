
# Paste your entire Python code below this line
import pandas as pd
import matplotlib.pyplot as plt

# load the data
df = pd.read_csv("netflix_titles.csv")

# clean the data
df = df.dropna(subset=["type", "release_year", "rating", "country", "duration"])


# No.of tv-shows and movies
type_counts = df["type"].value_counts()
plt.figure(figsize=(8,6))
plt.bar(type_counts.index, type_counts.values, color=["skyblue", "orange"], label="Movies vs Tv-shows")
plt.legend()
plt.xlabel("Type")
plt.ylabel("Counts")
plt.tight_layout()
plt.savefig("movies_vs_tv.png", dpi=300, bbox_inches="tight")
plt.show()


# Percentage of content ratings
rating_counts = df["rating"].value_counts()
plt.figure(figsize=(8,6))
plt.pie(rating_counts, labels=rating_counts.index, autopct="%1.1f%%", startangle=90, shadow=True)
plt.title("Percentage of ratings")
plt.tight_layout()
plt.savefig("ratings_distribution.png", dpi=300, bbox_inches="tight")
plt.show()


# duration of movies
movie_df = df[df["type"] == "Movie"].copy()
movie_df["duration_int"] = movie_df["duration"].str.replace("min", "", regex=False).astype(int)
plt.figure(figsize=(8,6))
plt.hist(movie_df["duration_int"], bins=30, color="purple", edgecolor="black")
plt.xlabel("Duration(minutes)")
plt.ylabel("No of movies")
plt.tight_layout()
plt.savefig("movie_duration_histogram.png", dpi=300, bbox_inches="tight")
plt.show()



# Release year vs no.of shows
release_counts = df["release_year"].value_counts().sort_index()
plt.figure(figsize=(8,6))
plt.scatter(release_counts.index, release_counts.values, color="red")
plt.title("Release year vs no.of shows")
plt.xlabel("Release year")
plt.ylabel("Number of shows")
plt.tight_layout()
plt.savefig("release_year_vs_shows.png", dpi=300, bbox_inches="tight")
plt.show()



content_by_year = df.groupby(["release_year", "type"]).size().unstack().fillna(0)
fig, ax = plt.subplots(1,2, figsize=(8,6))

# no of movies per year
ax[0].plot(content_by_year.index, content_by_year["Movie"], color="blue")
ax[0].set_title("Movies released per year")
ax[0].set_xlabel("year")
ax[0].set_ylabel("number of movies")

# no of shows per year
ax[1].plot(content_by_year.index, content_by_year["TV Show"], color="black")
ax[1].set_title("tv Show released per year")
ax[1].set_xlabel("year")
ax[1].set_ylabel("number of tv shows")

fig.suptitle("comparison of movies vs Tv-shows over the years")
plt.tight_layout()
plt.savefig("movies_vs_tv_over_years.png", dpi=300, bbox_inches="tight")
plt.show()



# top 10 shows
country_counts = df["country"].value_counts().head(10)
plt.barh(country_counts.index, country_counts.values, color="teal")
plt.title("top 10 country by most shows")
plt.ylabel("country")
plt.xlabel("no of shows")
plt.tight_layout()
plt.savefig("top_10_countries.png", dpi=300, bbox_inches="tight")
plt.show()
