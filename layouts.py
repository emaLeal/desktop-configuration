from colors import return_colors
from libqtile import layout
from libqtile.config import Match

white, gray, black, darkred, red = return_colors()

def get_layouts():
    return [
        layout.MonadTall(
        border_focus=darkred,
        border_width = 1,
        margin=4
         ),
        layout.Floating(
        float_rules=[
        # Reglas por defecto de Qtile
            *layout.Floating.default_float_rules,
            Match(wm_class="confirmreset"),  # gitk
            Match(wm_class="makebranch"),  # gitk
            Match(wm_class="maketag"),  # gitk
            Match(wm_class="ssh-askpass"),  # ssh-askpass
            Match(title="branchdialog"),  # gitk
            Match(title="pinentry"),  # GPG key password entry
        
            # REGLA PARA COPYQ
            Match(wm_class="copyq"), 
    ]
)
   ]

