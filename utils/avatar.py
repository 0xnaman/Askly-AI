"""The bot avatar drawing."""
from utils.config import BOT_COLORS

# --- Custom Bot SVG Renderer ---
def render_bot_avatar_svg(color_name: str, face: str, topper: str, size: int = 120) -> str:
    c = BOT_COLORS.get(color_name, "#0B7A4B")
    bg_soft = "#E6F4EC" if color_name == "Green" else "#F1F5F9"
    if topper == "Antenna":
        top_svg = f'<line x1="60" y1="24" x2="60" y2="38" stroke="{c}" stroke-width="5" stroke-linecap="round"/><circle cx="60" cy="20" r="6" fill="#FACC15"/>'
    elif topper == "Cap":
        top_svg = f'<polygon points="60,16 32,29 60,40 88,29" fill="#1E293B"/><rect x="44" y="34" width="32" height="7" rx="3" fill="#1E293B"/><line x1="88" y1="29" x2="88" y2="45" stroke="#FACC15" stroke-width="2.5"/>'
    else:
        top_svg = f'<path d="M26,58 A34,34 0 0,1 94,58" fill="none" stroke="#1E293B" stroke-width="6"/><rect x="20" y="52" width="12" height="22" rx="6" fill="#1E293B"/><rect x="88" y="52" width="12" height="22" rx="6" fill="#1E293B"/>'

    if face == "Happy":
        face_svg = (
            '<circle cx="46" cy="59" r="5" fill="#FFFFFF"/>'
            '<circle cx="74" cy="59" r="5" fill="#FFFFFF"/>'
            '<path d="M46,72 Q60,84 74,72" fill="none" stroke="#FFFFFF" stroke-width="4" stroke-linecap="round"/>'
        )
    elif face == "Cool":
        face_svg = (
            '<rect x="38" y="53" width="18" height="10" rx="3" fill="#FFFFFF"/>'
            '<rect x="64" y="53" width="18" height="10" rx="3" fill="#FFFFFF"/>'
            '<line x1="56" y1="57" x2="64" y2="57" stroke="#FFFFFF" stroke-width="3"/>'
            '<path d="M50,74 L70,71" fill="none" stroke="#FFFFFF" stroke-width="3.5" stroke-linecap="round"/>'
        )
    else:
        face_svg = (
            '<line x1="41" y1="59" x2="51" y2="59" stroke="#FFFFFF" stroke-width="4" stroke-linecap="round"/>'
            '<line x1="69" y1="59" x2="79" y2="59" stroke="#FFFFFF" stroke-width="4" stroke-linecap="round"/>'
            '<line x1="50" y1="73" x2="70" y2="73" stroke="#FFFFFF" stroke-width="3.5" stroke-linecap="round"/>'
        )

    return f'''
    <svg width="{size}" height="{size}" viewBox="0 0 120 120" xmlns="http://www.w3.org/2000/svg">
        <circle cx="60" cy="60" r="56" fill="{bg_soft}"/>
        {top_svg}
        <rect x="30" y="38" width="60" height="50" rx="22" fill="{c}"/>
        <rect x="38" y="47" width="44" height="32" rx="14" fill="#0F172A" fill-opacity="0.72"/>
        {face_svg}
        <rect x="42" y="92" width="36" height="12" rx="6" fill="{c}"/>
    </svg>
    '''
