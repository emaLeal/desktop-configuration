#!/bin/bash

# Espera un momento para asegurar que el entorno gráfico esté listo
sleep 2

# Configuración del teclado (añadimos & por si acaso)
setxkbmap latam &

# Gestor de red
nm-applet &

# Portapapeles
copyq &

# Compositor de ventanas (transparencias y sombras)
# Usar -b suele ser buena idea para ejecutarlo como demonio/fondo
picom -b &

flameshot gui &

dunst &
