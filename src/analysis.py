def content_type_distribution(df):
    return df['type'].value_counts()

def content_growth(df):
    return df['year_added'].value_counts().sort_index()

def top_countries(df, n=10):
    return df['country'].value_counts().head(n)

def genre_distribution(df):
    # Extract and explode genres
    genres = df['listed_in'].str.split(', ')
    all_genres = genres.explode()
    return all_genres.value_counts()

def duration_analysis(df):
    # Separate Movies and TV Shows
    movies = df[df['type'] == 'Movie'].copy()
    tv_shows = df[df['type'] == 'TV Show'].copy()
    
    # Parse numeric duration
    movies['duration_min'] = movies['duration'].str.extract(r'(\d+)').astype(float)
    tv_shows['seasons'] = tv_shows['duration'].str.extract(r'(\d+)').astype(float)
    
    return movies['duration_min'], tv_shows['seasons']

def rating_distribution(df):
    return df['rating'].value_counts()