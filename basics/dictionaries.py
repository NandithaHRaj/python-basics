#Doctionary - Collection of key value pairs
alien = { 'color': 'green', 'points': 5}
print(alien['color'])
print(alien['points'])
#Adding new pair
alien['x_pos'] = 0
alien['y_pos'] = 20
print(alien)
#Removing keypairs
del alien['points']
print(alien)
#Dictionary of similar objects
fav_lang = {
    'mark':'c',
    'john':'c#',
    'lisa':'python',
    }
print(fav_lang)
#Using get() to access values
point_val = alien.get('points','No point value assigned.')
print(point_val)
#return default None if no arg is passed and key doesn't exist
print(alien.get('length'))