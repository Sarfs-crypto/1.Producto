"""
Módulo de temas claro/oscuro
Cumple con: Implementar al menos 2 temas visuales intercambiables
"""


class Themes:
    # Tema claro
    light = {
        'name': 'light',
        'bg': '#f0f0f0',
        'bg_secondary': '#ffffff',
        'fg': '#000000',
        'fg_secondary': '#333333',
        'button_bg': '#e1e1e1',
        'button_fg': '#000000',
        'entry_bg': '#ffffff',
        'entry_fg': '#000000',
        'tree_bg': '#ffffff',
        'tree_fg': '#000000',
        'tree_selected': '#0078d7',
        'title_bg': '#2C3E50',
        'title_fg': '#ffffff'
    }

    # Tema oscuro
    dark = {
        'name': 'dark',
        'bg': '#2d2d2d',
        'bg_secondary': '#3d3d3d',
        'fg': '#ffffff',
        'fg_secondary': '#cccccc',
        'button_bg': '#4d4d4d',
        'button_fg': '#ffffff',
        'entry_bg': '#4d4d4d',
        'entry_fg': '#ffffff',
        'tree_bg': '#3d3d3d',
        'tree_fg': '#ffffff',
        'tree_selected': '#0078d7',
        'title_bg': '#1a1a2e',
        'title_fg': '#ffffff'
    }

    # Atributo current (no current_theme)
    current = light

    @classmethod
    def toggle(cls):
        """Cambiar entre tema claro y oscuro"""
        if cls.current == cls.light:
            cls.current = cls.dark
        else:
            cls.current = cls.light
        return cls.current

    @classmethod
    def aplicar_a_widget(cls, widget, tema=None):
        """Aplicar tema a un widget específico"""
        if tema is None:
            tema = cls.current

        try:
            widget.configure(bg=tema['bg'])

            # Configurar hijos si es necesario
            for child in widget.winfo_children():
                try:
                    child.configure(bg=tema['bg'], fg=tema['fg'])
                except:
                    pass
        except:
            pass