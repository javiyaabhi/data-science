import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px
import plotly.graph_objects as go

# --- STATIC PLOTS (for main.py / reports) ---

def plot_content_type_static(dist, save_path=None):
    plt.figure(figsize=(8, 6))
    plt.pie(dist.values, labels=dist.index, autopct='%1.1f%%', colors=['#E50914', '#221F1F'])
    plt.title('Content Type Distribution')
    if save_path:
        plt.savefig(save_path)
    plt.close()

def plot_growth_static(growth, save_path=None):
    plt.figure(figsize=(12, 6))
    sns.lineplot(x=growth.index, y=growth.values, color='#E50914', marker='o')
    plt.title('Content Growth Over Time')
    if save_path:
        plt.savefig(save_path)
    plt.close()

def plot_top_countries_static(countries, save_path=None):
    plt.figure(figsize=(12, 6))
    sns.barplot(x=countries.values, y=countries.index, hue=countries.index, palette='Reds_r', legend=False)
    plt.title('Top 10 Countries with Most Content')
    if save_path:
        plt.savefig(save_path)
    plt.close()

# --- INTERACTIVE PLOTS (for Streamlit) ---

def plot_content_type(dist):
    fig = px.pie(
        names=dist.index, 
        values=dist.values, 
        title='Content Type Distribution',
        color_discrete_sequence=['#E50914', '#221F1F'],
        hole=0.4
    )
    fig.update_traces(textinfo='percent+label')
    fig.update_layout(
        height=450, 
        margin=dict(l=20, r=20, t=50, b=20),
        template="plotly_dark"
    )
    return fig

def plot_growth(growth):
    fig = px.line(
        x=growth.index, 
        y=growth.values, 
        title='Content Added Over Years',
        labels={'x': 'Year', 'y': 'Count'},
        color_discrete_sequence=['#E50914']
    )
    fig.update_layout(
        hovermode='x unified', 
        height=450, 
        margin=dict(l=20, r=20, t=50, b=20),
        template="plotly_dark"
    )
    return fig

def plot_top_countries(countries):
    fig = px.bar(
        x=countries.values, 
        y=countries.index, 
        orientation='h',
        title='Top 10 Countries with Most Content',
        labels={'x': 'Count', 'y': 'Country'},
        color=countries.values,
        color_continuous_scale='Reds'
    )
    fig.update_layout(
        yaxis={'categoryorder':'total ascending'}, 
        height=450, 
        margin=dict(l=20, r=20, t=50, b=20),
        template="plotly_dark"
    )
    return fig

def plot_genres(genres_dist):
    top_genres = genres_dist.head(15)
    fig = px.bar(
        x=top_genres.values, 
        y=top_genres.index, 
        orientation='h',
        title='Top 15 Genres on Netflix',
        labels={'x': 'Count', 'y': 'Genre'},
        color=top_genres.values,
        color_continuous_scale='Reds'
    )
    fig.update_layout(
        yaxis={'categoryorder':'total ascending'}, 
        height=450, 
        margin=dict(l=20, r=20, t=50, b=20),
        template="plotly_dark"
    )
    return fig

def plot_duration_dist(movie_durations):
    fig = px.histogram(
        movie_durations, 
        nbins=50, 
        title='Distribution of Movie Durations',
        labels={'value': 'Duration (minutes)'},
        color_discrete_sequence=['#E50914']
    )
    fig.update_layout(
        showlegend=False, 
        height=450, 
        margin=dict(l=20, r=20, t=50, b=20),
        template="plotly_dark"
    )
    return fig

def plot_ratings(ratings_dist):
    fig = px.bar(
        x=ratings_dist.index, 
        y=ratings_dist.values, 
        title='Rating Distribution',
        labels={'x': 'Rating', 'y': 'Count'},
        color_discrete_sequence=['#E50914']
    )
    fig.update_layout(
        height=450, 
        margin=dict(l=20, r=20, t=50, b=20),
        template="plotly_dark"
    )
    return fig
