"""Polapon (vaqtinchalik oʻrinbosar, rasmiy maskot emas): tik, tuxumda, yurakcha bilan, tumshugʻini koʻrsatib, yurib. 220x214."""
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
def polapon(p,h):
    tana='<path d="M110 28C152 28 170 58 172 92C174 116 184 130 180 154C176 182 146 194 110 194C74 194 44 182 40 154C36 130 46 116 48 92C50 58 68 28 110 28Z" fill="url(#%st)"/><ellipse cx="110" cy="158" rx="42" ry="29" fill="#FFF0B8" opacity=".78"/><path d="M96 150l4 4 4-4M116 150l4 4 4-4M106 164l4 4 4-4" stroke="#F0C45A" stroke-width="2.6" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'%p
    yonoq=f'<ellipse cx="70" cy="102" rx="16" ry="11" fill="url(#{p}y)"/><ellipse cx="150" cy="102" rx="16" ry="11" fill="url(#{p}y)"/>'
    yumuq='<path d="M75 88Q85 77 95 88M125 88Q135 77 145 88" stroke="#33211B" stroke-width="4.6" fill="none" stroke-linecap="round"/>'
    ochiq='<circle cx="86" cy="86" r="7" fill="#33211B"/><circle cx="134" cy="86" r="7" fill="#33211B"/><circle cx="83.800" cy="83.500" r="2.300" fill="#FFF"/><circle cx="131.800" cy="83.500" r="2.300" fill="#FFF"/>'
    qiya='<circle cx="87" cy="87" r="7" fill="#33211B"/><circle cx="133" cy="87" r="7" fill="#33211B"/><circle cx="88.500" cy="90" r="2.300" fill="#FFF"/><circle cx="131.500" cy="90" r="2.300" fill="#FFF"/>'
    tum='<path d="M98 95Q110 84 122 95Q119 99 110 99.500Q101 99 98 95Z" fill="#F08A3C"/><path d="M100.500 98Q110 102 119.500 98Q116 109 110 109Q104 109 100.500 98Z" fill="#D86A28"/>'
    oyoq='<path d="M90 184V202M90 202l-10 3M90 202l9 3M130 184V202M130 202l-9 3M130 202l10 3" stroke="#E8833A" stroke-width="6" stroke-linecap="round" fill="none"/>'
    chap='<path d="M44 116C24 122 20 146 34 160C46 156 52 142 50 124Z" fill="#F3B437"/>'; ong='<path d="M176 116C196 122 200 146 186 160C174 156 168 142 170 124Z" fill="#F3B437"/>'
    soya='<ellipse cx="110" cy="207" rx="46" ry="6" fill="#3B2A55" opacity=".14"/>'; kok=KOK.format(110,34,1.05)
    if h=='quchoq':   # yurakchani bagʻriga bosgan
        yurak='<path d="M110 178C92 166 84 156 86 146C88 137 101 135 110 145C119 135 132 137 134 146C136 156 128 166 110 178Z" fill="#F08C7B"/><path d="M94 148Q96 142 102 143" stroke="#FFF" stroke-width="3" fill="none" stroke-linecap="round" opacity=".7"/>'
        q='<path d="M46 118C34 132 44 158 72 166C86 170 98 166 98 159C98 152 86 152 76 146C64 139 60 128 56 118Z" fill="#F3B437"/><path d="M174 118C186 132 176 158 148 166C134 170 122 166 122 159C122 152 134 152 144 146C156 139 160 128 164 118Z" fill="#F3B437"/>'
        return defs(p)+soya+oyoq+kok+tana.split('<path d="M96 150')[0]+yurak+q+yonoq+yumuq+tum
    if h=='burun':   # oʻng qanoti tumshugʻida
        q='<path d="M176 118C188 134 176 152 156 146C140 141 128 126 120 112C116 104 124 100 130 106C140 118 152 122 164 112Z" fill="#F3B437" stroke="#FFD25A" stroke-width="2"/>'
        return defs(p)+soya+oyoq+kok+chap+tana+yonoq+qiya+tum+q
    # yurish: bir oyogʻi koʻtarilgan, qanotlari muvozanatda
    o='<path d="M94 184L86 202M86 202l-11 2M86 202l8 5" stroke="#E8833A" stroke-width="6" stroke-linecap="round" fill="none"/><path d="M130 182L146 193M146 193l12-4M146 193l10 6" stroke="#E8833A" stroke-width="6" stroke-linecap="round" fill="none"/>'
    q='<path d="M50 112C30 104 12 110 8 124C22 134 40 134 52 128ZM170 112C190 104 208 110 212 124C198 134 180 134 168 128Z" fill="#F3B437"/>'
    return defs(p)+'<ellipse cx="98" cy="209" rx="42" ry="5" fill="#3B2A55" opacity=".14"/>'+f'<g transform="rotate(5 110 200)">{o}{kok}{q}{tana}{yonoq}{ochiq}{tum}</g>'
