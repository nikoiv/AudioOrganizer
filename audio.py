import os
import shutil
from mutagen import File
from mutagen.id3 import ID3NoHeaderError

def organizar_musica(directorio_origen):
    extensiones = ('.mp3', '.flac', '.m4a', '.ogg', '.wav')

    for archivo in os.listdir(directorio_origen):
        if archivo.lower().endswith(extensiones):
            ruta_completa = os.path.join(directorio_origen, archivo)
            
            try:
                audio = File(ruta_completa, easy=True)
                titulo = audio.get('title', [None])[0]
                album = audio.get('album', ['Sin Album'])[0]
                
                if titulo:
                    caracteres_invalidos = '<>:"/\\|?*'
                    nombre_limpio = "".join(c for c in titulo if c not in caracteres_invalidos).rstrip('. ')
                    album_limpio = "".join(c for c in album if c not in caracteres_invalidos).rstrip('. ')
                    
                    extension = os.path.splitext(archivo)[1]
                    nuevo_nombre = f"{nombre_limpio}{extension}"
                    ruta_album = os.path.join(directorio_origen, album_limpio)
                    if not os.path.exists(ruta_album):
                        os.makedirs(ruta_album)
                    
                    nueva_ruta = os.path.join(ruta_album, nuevo_nombre)
                    shutil.move(ruta_completa, nueva_ruta)
                    print(f"Procesado: {archivo} -> {album_limpio}/{nuevo_nombre}")
                else:
                    print(f"Saltado (sin título en tags): {archivo}")
                    
            except Exception as e:
                print(f"Error procesando {archivo}: {e}")

if __name__ == "__main__":
    ruta = input("Introduce la ruta de la carpeta con música: ")
    organizar_musica(ruta)
