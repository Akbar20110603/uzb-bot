from aiogram.types import ReplyKeyboardMarkup, KeyboardButton, InlineKeyboardMarkup, InlineKeyboardButton


reply_buttons = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="/toshkent"), KeyboardButton(text="/samarqand"), KeyboardButton(text="/andijon")],
        [KeyboardButton(text="/fargona"), KeyboardButton(text="/buxoro"), KeyboardButton(text="/navoiy")],
        [KeyboardButton(text="/namangan"), KeyboardButton(text="/sirdaryo"), KeyboardButton(text="/xorazm")],
        [KeyboardButton(text="/surxondaryo"), KeyboardButton(text="/qashqadaryo"), KeyboardButton(text="/jizzax")]
    ],resize_keyboard=True
)
    



inline_toshkent_buttons = InlineKeyboardMarkup(
    inline_keyboard=[
        [InlineKeyboardButton(text="/olmaliq", callback_data="olmaliq"), InlineKeyboardButton(text="/chirchiq", callback_data="chirchiq"), InlineKeyboardButton(text="/bekabad", callback_data="bekabad"), InlineKeyboardButton(text="/parkent", callback_data="parkent"), InlineKeyboardButton(text="/yangiyol", callback_data="yangiyol")]
    ]
)

inline_samarqand_buttons = InlineKeyboardMarkup(
    inline_keyboard=[
        [InlineKeyboardButton(text="/samarqand", callback_data="samarqand"), InlineKeyboardButton(text="/jomboy", callback_data="jomboy"), InlineKeyboardButton(text="/kattaqorgon", callback_data="kattaqorgon"), InlineKeyboardButton(text="/nurobod", callback_data="nurobod"), InlineKeyboardButton(text="/urgut", callback_data="urgut")]
    ]
)

inline_andijon_buttons = InlineKeyboardMarkup(
    inline_keyboard=[
        [InlineKeyboardButton(text="/andijon", callback_data="andijon"), InlineKeyboardButton(text="/asaka", callback_data="asaka"), InlineKeyboardButton(text="/shahrihon", callback_data="shahrihon"), InlineKeyboardButton(text="/xojaobod", callback_data="xojaobod"), InlineKeyboardButton(text="/marhamat", callback_data="marhamat")]
    ]
)
inline_fargona_buttons = InlineKeyboardMarkup(
    inline_keyboard=[
        [InlineKeyboardButton(text="/fargona", callback_data="fargona"), InlineKeyboardButton(text="/kokand", callback_data="kokad"), InlineKeyboardButton(text="/quva", callback_data="quva"), InlineKeyboardButton(text="/rishton", callback_data="rishton"), InlineKeyboardButton(text="/xonqa", callback_data="xonqa")]
    ]
)
inline_buxoro_buttons = InlineKeyboardMarkup(
    inline_keyboard=[
        [InlineKeyboardButton(text="/buxoro", callback_data="buxoro"), InlineKeyboardButton(text="/kogon", callback_data="kogon"), InlineKeyboardButton(text="/romitan", callback_data="romitan"), InlineKeyboardButton(text="/gijduvon", callback_data="gijduvon"), InlineKeyboardButton(text="/jondor", callback_data="jondor")]
    ]
)

inline_navoiy_buttons = InlineKeyboardMarkup(
    inline_keyboard=[
        [InlineKeyboardButton(text="/navbahor", callback_data="navbahor"), InlineKeyboardButton(text="/zafarobod", callback_data="zafarobod"), InlineKeyboardButton(text="/uchquduq", callback_data="uchquduq"), InlineKeyboardButton(text="/karmana", callback_data="karmana"), InlineKeyboardButton(text="/nurota", callback_data="nurota")]
    ]
)

inline_namangan_buttons = InlineKeyboardMarkup(
    inline_keyboard=[
        [InlineKeyboardButton(text="/namangan", callback_data="namangan"), InlineKeyboardButton(text="/chust", callback_data="chust"), InlineKeyboardButton(text="/pop", callback_data="pop"), InlineKeyboardButton(text="/tashkent", callback_data="tashkent"), InlineKeyboardButton(text="/uychi", callback_data="uychi")]
    ]
)

inline_sirdaryo_buttons = InlineKeyboardMarkup(
    inline_keyboard=[
        [InlineKeyboardButton(text="/guliston", callback_data="guliston"), InlineKeyboardButton(text="/yangiyol", callback_data="yangiyol"), InlineKeyboardButton(text="/akaltyn", callback_data="akaltyn"), InlineKeyboardButton(text="/sirdaryo", callback_data="sirdaryo"), InlineKeyboardButton(text="/baytursunov", callback_data="baytursunov")]
    ]
)

inline_xorazm_buttons = InlineKeyboardMarkup(
    inline_keyboard=[
        [InlineKeyboardButton(text="/urganch", callback_data="urganch"), InlineKeyboardButton(text="/xazorasp", callback_data="xazorasp"), InlineKeyboardButton(text="/yangibozor", callback_data="yangibozor"), InlineKeyboardButton(text="/shovol", callback_data="shovol"), InlineKeyboardButton(text="/gurlan", callback_data="gurlan")]
    ]
)

inline_surxondaryo_buttons = InlineKeyboardMarkup(
    inline_keyboard=[
        [InlineKeyboardButton(text="/termez", callback_data="termez"), InlineKeyboardButton(text="/shirin", callback_data="shirin"), InlineKeyboardButton(text="/boysun", callback_data="boysun"), InlineKeyboardButton(text="/uzun", callback_data="uzun"), InlineKeyboardButton(text="/jarqorgon", callback_data="jarqorgon")]
    ]
)

inline_qashqadaryo_buttons = InlineKeyboardMarkup(
    inline_keyboard=[
        [InlineKeyboardButton(text="/karshi", callback_data="karshi"), InlineKeyboardButton(text="/shaxrisabz", callback_data="shaxrisabz"), InlineKeyboardButton(text="/kitob", callback_data="kitob"), InlineKeyboardButton(text="/dehqonobod", callback_data="dehqonobod"), InlineKeyboardButton(text="/miskin", callback_data="miskin")]
    ]
)

inline_jizzax_buttons = InlineKeyboardMarkup(
    inline_keyboard=[
        [InlineKeyboardButton(text="/jizzax", callback_data="jizzax"), InlineKeyboardButton(text="/zarafshan", callback_data="zarafshan"), InlineKeyboardButton(text="/arnasoy", callback_data="arnasoy"), InlineKeyboardButton(text="/zafarabad", callback_data="zafarabad"), InlineKeyboardButton(text="/gallaorol", callback_data="gallaorol")]
    ]
)