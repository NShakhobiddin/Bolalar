"""Polapon (vaqtinchalik, yumshoq uslub): tuxumdan chiqayotgan va tik turgan holati."""
def defs(p): return f'<defs><radialGradient id="{p}t" cx=".4" cy=".3" r=".8"><stop offset="0" stop-color="#FFE48A"/><stop offset=".6" stop-color="#FFD25A"/><stop offset="1" stop-color="#F3B437"/></radialGradient><radialGradient id="{p}y"><stop offset="0" stop-color="#F58A5B" stop-opacity=".65"/><stop offset="1" stop-color="#F58A5B" stop-opacity="0"/></radialGradient><linearGradient id="{p}q" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FFFDF8"/><stop offset="1" stop-color="#EBDDCB"/></linearGradient></defs>'
def yuz(x,y,k): 
    return f'<g transform="translate({x} {y}) scale({k})"><ellipse cx="-38" cy="14" rx="15" ry="11" fill="url(#PYy)"/><ellipse cx="38" cy="14" rx="15" ry="11" fill="url(#PYy)"/><circle cx="-24" cy="-2" r="6.6" fill="#33211B"/><circle cx="24" cy="-2" r="6.6" fill="#33211B"/><circle cx="-26" cy="-4.4" r="2.1" fill="#FFF"/><circle cx="22" cy="-4.4" r="2.1" fill="#FFF"/><path d="M-11 6Q0-4 11 6Q8 9 0 9.500Q-8 9-11 6Z" fill="#F08A3C"/><path d="M-9 8.500Q0 12 9 8.500Q5 17 0 17Q-5 17-9 8.500Z" fill="#D86A28"/></g>'
KOK='<path d="M0 2C-10-2-14-12-10-20C-4-18-1-10 0-4C0-14 4-24 11-27C15-18 10-6 2 2Z" fill="#F3B437" transform="translate({} {}) scale({})"/>'
def tuxumda(p='j'):
    s=defs(p)+'<ellipse cx="110" cy="206" rx="58" ry="8" fill="#6B4A1E" opacity=".12"/>'
    s+=KOK.format(110,40,1.05)+f'<path d="M110 36C152 36 172 68 172 104C172 122 178 134 176 148L44 148C42 134 48 122 48 104C48 68 68 36 110 36Z" fill="url(#{p}t)"/><path d="M50 112C36 116 32 134 42 144L56 140ZM170 112C184 116 188 134 178 144L164 140Z" fill="#F3B437"/>'
    s+=yuz(110,92,1).replace('PY',p)
    s+=f'<path d="M36 134L54 146L70 130L88 148L108 130L128 148L148 130L166 146L184 134C188 178 156 206 110 206C64 206 32 178 36 134Z" fill="url(#{p}q)"/><path d="M52 166C58 182 72 192 88 196" stroke="#FFF" stroke-width="5" stroke-linecap="round" fill="none" opacity=".9"/>'
    return s
def tik(p='j',k=''):
    s=defs(p)+'<ellipse cx="110" cy="206" rx="46" ry="6" fill="#3B2A55" opacity=".14"/>'
    s+='<path d="M90 184V202M90 202l-10 3M90 202l9 3M130 184V202M130 202l-9 3M130 202l10 3" stroke="#E8833A" stroke-width="6" stroke-linecap="round" fill="none"/>'
    s+=KOK.format(110,34,1.05)+f'<path d="M110 28C152 28 170 58 172 92C174 116 184 130 180 154C176 182 146 194 110 194C74 194 44 182 40 154C36 130 46 116 48 92C50 58 68 28 110 28Z" fill="url(#{p}t)"/><ellipse cx="110" cy="158" rx="40" ry="28" fill="#FFF0B8" opacity=".75"/>'
    s+='<path d="M44 116C24 122 20 146 34 160C46 156 52 142 50 124ZM176 116C196 122 200 146 186 160C174 156 168 142 170 124Z" fill="#F3B437"/>'
    return s+yuz(110,88,1).replace('PY',p)
