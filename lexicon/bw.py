# Buckwalter (QAC) -> Arabic letters. Diacritics are dropped unless keep_marks=True.
BW = {
 "'":"ء","|":"آ",">":"أ","&":"ؤ","<":"إ","}":"ئ","A":"ا","b":"ب","p":"ة","t":"ت","v":"ث",
 "j":"ج","H":"ح","x":"خ","d":"د","*":"ذ","r":"ر","z":"ز","s":"س","$":"ش","S":"ص","D":"ض",
 "T":"ط","Z":"ظ","E":"ع","g":"غ","f":"ف","q":"ق","k":"ك","l":"ل","m":"م","n":"ن","h":"ه",
 "w":"و","Y":"ى","y":"ي","{":"ا",
}
MARKS = set("FNKaui~o`^:")  # tanween, harakat, shadda, sukun, dagger alif, maddah, etc.
def bw_to_ar(s, keep_marks=False):
    out=[]
    for ch in s:
        if ch in BW: out.append(BW[ch])
        elif keep_marks and ch in MARKS: out.append(ch)
        # ignore '_' (tatweel) and any unknown mark
    return "".join(out)
# Skeleton used only to compare the QAC forms with the Husban text.
def skeleton_ar(s):
    import unicodedata,re
    s=unicodedata.normalize("NFC",s)
    s=re.sub(r"[\u064B-\u065F\u0670\u06D6-\u06ED\u0640]","",s)
    trans={"أ":"ا","إ":"ا","آ":"ا","ٱ":"ا","ؤ":"و","ئ":"ي","ى":"ي","ة":"ه","ء":"","ي":"ي"}
    return "".join(trans.get(c,c) for c in s)
