# auto-wallpaper

<table>
	<tr>
		<td>
			<img width=250 src="https://github.com/user-attachments/assets/a8032614-4757-4cc9-b27c-1f7a37a918e7"
		</td>
		<td>
			<h3>Automatically adapting desktop wallpaper</h3><p>A Python app that automatically changes desktop wallpapers based on time of day and current weather conditions.</p><ul><li>Day or night wallpaper scheduling<li>Weather API integration</li><li>Runs as systemd user service</li><li>Gnome integration</li></ul>
		</td>
	</tr>
</table>

### Current working on:

- GUI
- installation script 
### Progression

- setup Python virtual enviornment for better maintainability 
- configured enviornment variables to protect api keys
- run as daemon on login using systemd
- wallpaper sets a day and night wallpaper accordingly 
- during the day wallpaper changes based on input from weather api 
- configured the wallpaper using gsettings 
