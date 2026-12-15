from nicegui import ui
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
    ui.label('Register New Artist').classes('text-2xl font-bold mt-6')

#View Artist Page
@ui.page('/view-artists')
def view_artists():
    navigation()
    ui.separator()
    ui.label('Registered Artists').classes('text-2xl font-bold mt-6')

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
