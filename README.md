# auto-wallpaper

<img src="https://github.com/user-attachments/assets/a8032614-4757-4cc9-b27c-1f7a37a918e7" width="210" align="left" hspace="20">

<h3>Automatically adapting desktop wallpaper</h3>

<p>A Python app that automatically changes desktop wallpapers based on time of day and current weather conditions.</p>
<p>
  &emsp;●&ensp;Day and night wallpaper scheduling<br>
  &emsp;●&ensp;Weather API integration<br>
  &emsp;●&ensp;Runs as a systemd user service<br>
  &emsp;●&ensp;GNOME integration
</p>

### Currently working on

- [ ] GUI
- [ ] installation script

### Implemented features

- [x] setup Python virtual environment for better maintainability 
- [x] configured environment variables for API key management
- [x] run as user service using systemd
- [x] wallpaper sets a day and night wallpaper accordingly 
- [x] during the day wallpaper changes based on input from weather api 
- [x] configured the wallpaper using gsettings 
