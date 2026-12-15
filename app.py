from nicegui import ui
from add_artist import add_artist as create_artist
from retrieveartists import retrieve_artists
from formatting import format_text, format_genre
def navigation():
    ui.label('OHGEE SOUNDS').classes('text-3xl font-bold text-blue-600')
    ui.label('Artist Management System').classes('text-lg text-gray-600')
    with ui.row().classes('gap-3 mt-4'):
        ui.button('Dashboard', on_click=lambda: ui.navigate.to('/'))
        ui.button('Add Artist', on_click=lambda: ui.navigate.to('/add-artist'))
        ui.button('View Artist', on_click=lambda: ui.navigate.to('/view-artists'))
        ui.button('Update Artist', on_click=lambda: ui.navigate.to('/update-artist'))
        ui.button('Delete Artist', on_click=lambda: ui.navigate.to('/delete-artist'))
    
#Main Dashboard
@ui.page('/')
def dashboard():
    navigation()
    ui.separator()
    ui.label('Welcome to Ohgee Sounds').classes('text-2xl font-bold mt-6')
    ui.label('Manage your artists from one place').classes('text-gray-600')

#Add Artist Page
@ui.page('/add-artist')
def add_artist():
    navigation()
    ui.separator()
    ui.label('Register New Artist').classes(
        'text-2xl font-bold mt-6'
    )
    artist_name = ui.input('Artist Name')
    genre = ui.input('Music Genre')
    def submit_artist():
        result = create_artist(
            artist_name.value or '',
            genre.value or ''
        )
        if 'successfully' in result.lower():
            ui.notify(
                result,
                type='positive',
                position='top',
                timeout=4000
            )
            artist_name.value = ''
            genre.value = ''
        else:
            ui.notify(
                result,
                type='negative',
                position='top',
                timeout=5000
            )
    ui.button(
        'Submit',
        on_click=submit_artist
    ).classes('bg-blue-600 text-white')

#View Artist Page
@ui.page('/view-artists')
def view_artists():
    navigation()
    ui.separator()
    ui.label('Registered Artists').classes(
        'text-2xl font-bold mt-6'
    )
    try:
        artists = retrieve_artists()
        if artists:
            #Format the artist names and genres for display
            for artist in artists:
                artist['artist_name'] = format_text(artist['artist_name'])
                artist['genre'] = format_genre(artist['genre'])
            columns = [
                {
                    'name': 'artist_id',
                    'label': 'Artist ID',
                    'field': 'artist_id',
                    'align': 'left'
                },
                {
                    'name': 'artist_name',
                    'label': 'Artist Name',
                    'field': 'artist_name',
                    'align': 'left'
                },
                {
                    'name': 'genre',
                    'label': 'Genre',
                    'field': 'genre',
                    'align': 'left'
                }
            ]
            ui.table(
                columns=columns,
                rows=artists,
                row_key='artist_id'
            ).classes('w-full mt-4')
        else:
            ui.label('No registered artists found.').classes(
                'text-gray-500 mt-4'
            )
    except Exception as e:
        ui.notify(
            str(e),
            type='negative'
            position='top',
        )
#Update Artist Page
@ui.page('/update-artist')
def update_artist():
    navigation()
    ui.separator()
    ui.label('Update Artist Details').classes('text-2xl font-bold mt-6')

#Delete Artist Page
@ui.page('/delete-artist')
def delete_artists():
    navigation()
    ui.separator()
    ui.label('Delete Artist').classes('text-2xl font-bold mt-6')

    #Start server
if __name__ == "__main__":
    ui.run(reload=False)
