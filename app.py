from nicegui import ui
def main():
    ui.label('OHGEE SOUNDS').classes('text-3xl font-bold text-blue-600')
    ui.label('Artist Management System').classes('text-lg text-gray-600')
    with ui.row():
        ui.button('Add Artist')
        ui.button('View Artist')
        ui.button('Update Artist')
        ui.button('Delete Artist')
    #Artist reg form
    with ui.card().classes('w-96'):
        ui.label('Register New Artist').classes('text-xl font-bold')
        artist_name = ui.input('Artist Name')
        genre = ui.input('Music Genre')
        ui.button('Submit')
    #Start server
    ui.run(reload=False)
if __name__ in {"__main__", "__mp_main__"}:
    main()

