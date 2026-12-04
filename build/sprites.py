"""
Pixel sprites used by generate_assets.py. Every sprite is original art drawn on a small grid.

Format:  "key": ("#base-colour", [rows])
Row characters:
  .  transparent          a  base colour (auto-shaded: lighter on top edge, darker on bottom edge)
  b  darker shade         c  lighter shade
  w  cream                k  near-black ink
  y  yellow   r  red   o  orange   g  green   u  blue
Rows may be any width up to 12; a sprite is centred in a 12x12 box.
"""

FONT3x5 = {
    "A": [".#.", "#.#", "###", "#.#", "#.#"],
    "J": ["..#", "..#", "..#", "#.#", ".#."],
    "S": [".##", "#..", ".#.", "..#", "##."],
    "T": ["###", ".#.", ".#.", ".#.", ".#."],
    "+": ["...", ".#.", "###", ".#.", "..."],
    "1": [".#.", "##.", ".#.", ".#.", "###"],
    "2": ["###", "..#", "###", "#..", "###"],
    "3": ["###", "..#", "###", "..#", "###"],
}


def glyph(ch):
    return FONT3x5[ch]


def letter_square(text, fg="k"):
    rows = [["a"] * 12 for _ in range(12)]
    xs = [2, 7]
    for ch, x0 in zip(text, xs):
        for r, line in enumerate(FONT3x5[ch]):
            for c, v in enumerate(line):
                if v == "#":
                    rows[4 + r][x0 + c] = fg
    return ["".join(r) for r in rows]


# Playing-card pips: small (5x5) for card corners, large (11) for the centre.
PIP_SMALL = {
    "heart":   [".a.a.", "aaaaa", "aaaaa", ".aaa.", "..a.."],
    "diamond": ["..a..", ".aaa.", "aaaaa", ".aaa.", "..a.."],
    "spade":   ["..a..", ".aaa.", "aaaaa", "aaaaa", "..a.."],
    "club":    [".aaa.", "aaaaa", "aaaaa", ".aaa.", "..a.."],
}
PIP_BIG = {
    "heart": [".aaa...aaa.", "aaaaa.aaaaa", "aaaaaaaaaaa", "aaaaaaaaaaa", "aaaaaaaaaaa",
              ".aaaaaaaaa.", "..aaaaaaa..", "...aaaaa...", "....aaa....", ".....a....."],
    "diamond": [".....a.....", "....aaa....", "...aaaaa...", "..aaaaaaa..", ".aaaaaaaaa.", "aaaaaaaaaaa",
                ".aaaaaaaaa.", "..aaaaaaa..", "...aaaaa...", "....aaa....", ".....a....."],
    "spade": [".....a.....", "....aaa....", "...aaaaa...", "..aaaaaaa..", ".aaaaaaaaa.", "aaaaaaaaaaa",
              "aaaaaaaaaaa", "aaaaaaaaaaa", ".aaa.a.aaa.", ".....a.....", "....aaa...."],
    "club": ["....aaa....", "...aaaaa...", "...aaaaa...", "....aaa....", ".aaa.a.aaa.", "aaaaaaaaaaa",
             "aaaaaaaaaaa", ".aaa.a.aaa.", ".....a.....", "....aaa....", "...aaaaa..."],
}

SPARKLE = ["..a..", "..a..", "aaaaa", "..a..", "..a.."]

SPRITES = {
    # ---------- LLM apps ----------
    "book": ("#5b8def", [
        ".aaaaaaaaaa.", ".aaaaaaaaaa.", ".aawwwwwwaa.", ".aawkkkkwaa.", ".aawwwwwwaa.",
        ".aaaaaaaaaa.", ".aaaaaaaaaa.", ".bbbbbbbbbb.", ".wwwwwwwwww.", ".bbbbbbbbbb."]),
    "robot": ("#2ed3c6", [
        ".....rr.....", ".....aa.....", "..aaaaaaaa..", ".aaaaaaaaaa.", ".aawwaawwaa.",
        ".aawkaawkaa.", ".aaaaaaaaaa.", ".aakkkkkkaa.", "..aaaaaaaa..", "..bb....bb.."]),
    "chain": ("#7ddc5a", [
        ".aaaaaa.....", ".a....a.....", ".a..aaaaaa..", ".a..a.a..a..", ".aaaaaa..a..",
        "....a....a..", "....aaaaaa.."]),
    "graph": ("#b784ff", [
        ".aaa....aaa.", ".aca....aca.", ".aaa....aaa.", "..b......b..", "...b....b...",
        "....b..b....", ".....aaa....", ".....aca....", ".....aaa...."]),
    "gem": ("#ff5c8a", [
        "...cccccc...", "..caaaaaac..", ".caaaaaaaac.", "aaaaaaaaaaaa", ".bbaaaaaabb.",
        "..bbaaaabb..", "...bbaabb...", "....bbbb....", ".....bb....."]),
    "drop": ("#ffb02e", [
        ".....aa.....", ".....aa.....", "....aaaa....", "....aaaa....", "...aacaaa...",
        "..aaccaaaa..", ".aaccaaaaaa.", ".aacaaaaaab.", ".aaaaaaaabb.", "..aaaaaabb..", "...bbbbbb..."]),
    "bubble": ("#e6e1d0", [
        ".aaaaaaaaaa.", "aaaaaaaaaaaa", "aakaaaaaaaaa", "aaakaaaaaaaa", "aaaakaaaaaaa",
        "aaakaakkkkaa", "aakaaaaaaaaa", "aaaaaaaaaaaa", ".aaaaaaaaaa.", "..aab.......",
        "..ab........", "..b........."]),
    # ---------- ML and evaluation ----------
    "torch": ("#ff6a2b", [
        ".....a......", "....aa......", "....aaa.....", "...aaaaa....", "..aaayaaa...",
        "..aayyyaa...", "..aayyyaa...", "...aayaa....", "....bbb.....", ".....w......",
        ".....w......", ".....w......"]),
    "scatter": ("#38a9ff", [
        "w...........", "w..aa.......", "w.aaaa......", "w..aa..oo...", "w.....oooo..",
        "w..aa..oo...", "w.aaaa......", "w..aa..oo...", "w.....oooo..", "wwwwwwwwwwww"]),
    "wave": ("#20c9a0", [
        ".a......a...", ".a..a...a.a.", ".a..a.a.a.a.", ".a.aa.a.aaa.", "aa.aa.aaaaa.",
        "aa.aa.aaaaa.", "bbbbbbbbbbbb", ".c.c.c.c.c.."]),
    "scan": ("#c8e84a", [
        "aaaa....aaaa", "a..........a", "a....ww....a", "a...w..w...a", "rrrrwwwwrrrr",
        "a...w..w...a", "a...w..w...a", "a..........a", "aaaa....aaaa"]),
    "target": ("#ff4d57", [
        "....aaaa....", "..aaaaaaaa..", ".aaawwwwaaa.", ".aawwaawwaa.", "aaawaaaawaaa",
        "aawaawwaawaa", "aawaawwaawaa", "aaawaaaawaaa", ".aawwaawwaa.", ".aaawwwwaaa.",
        "..aaaaaaaa..", "....aaaa...."]),
    # ---------- Backend ----------
    "bolt": ("#ffe14d", [
        ".......aaaa.", "......aaaa..", ".....aaaa...", "....aaaa....", "...aaaaaaa..",
        "..aaaaaaa...", "......aaa...", ".....aaa....", "....aaa.....", "....aa......",
        "...aa.......", "...a........"]),
    "rack": ("#aab4be", [
        ".aaaaaaaaaa.", ".awwaaaaagg.", ".aaaaaaaaaa.", "............", ".aaaaaaaaaa.",
        ".awwaaaaagg.", ".aaaaaaaaaa.", "............", ".aaaaaaaaaa.", ".awwaaaaagg.", ".aaaaaaaaaa."]),
    "arrows": ("#5cc8ff", [
        ".......a....", ".......aa...", "aaaaaaaaaa..", ".......aa...", ".......a....",
        "............", "....w.......", "...ww.......", "..wwwwwwwwww", "...ww.......", "....w......."]),
    "key": ("#e056d9", [
        "..aaaa......", ".aaaaaa.....", ".aa..aa.....", ".aa..aa.....", ".aaaaaa.....",
        "..aaaa......", "...aa.......", "...aaaa.....", "...aa.......", "...aaaa.....", "...aa......."]),
    "layers": ("#c78a5a", [
        "...cccccc...", "...cccccc...", "............", "..aaaaaaaa..", "..aaaaaaaa..",
        "............", ".bbbbbbbbbb.", ".bbbbbbbbbb."]),
    # ---------- Data ----------
    "cylinder": ("#3f6fd8", [
        "..cccccccc..", ".caaaaaaaac.", ".cccccccccc.", ".aaaaaaaaaa.", ".aaaaaaaaaa.",
        ".cccccccccc.", ".aaaaaaaaaa.", ".aaaaaaaaaa.", ".cccccccccc.", ".aaaaaaaaaa.", "..bbbbbbbb.."]),
    "prism": ("#6ee7f9", [
        ".....cb.....", "....ccbb....", "...cccbbb...", "..ccccbbbb..", ".cccccbbbbb.", "ccccccbbbbbb"]),
    "cube": ("#e5373d", [
        ".....cc.....", "...cccccc...", ".cccccccccc.", "cccccccccccc", "aaaaaabbbbbb",
        "aaaaaabbbbbb", "aaaaaabbbbbb", ".aaaaabbbbb.", "..aaaabbbb..", "...aaabbb...",
        "....aabb....", ".....ab....."]),
    "feather": ("#86c5ff", [
        ".........ccc", ".......ccaaa", "......caaaaa", ".....caaaaab", "....caaaaabb",
        "...caaaaabb.", "..caaaaabb..", ".caaaabbb...", "waaabbb.....", "w.bb........", "w..........."]),
    # ---------- Frontend ----------
    "atom": ("#61dafb", [
        "...aaaaaa...", ".aaa....aaa.", "aa.a....a.aa", "a...a..a...a", "a....cc....a",
        "a...cccc...a", "a....cc....a", "a...a..a...a", "aa.a....a.aa", ".aaa....aaa.",
        "...aaaaaa..."]),
    "orb_n": ("#d9d9d9", [
        "....aaaa....", "..aaaaaaaa..", ".aaaaaaaaaa.", ".aakaaaakaa.", "aaakkaaakaaa",
        "aaakakaakaaa", "aaakaakakaaa", "aaakaaakkaaa", ".aakaaaakaa.", ".aaaaaaaaaa.",
        "..aaaaaaaa..", "....aaaa...."]),
    "waves": ("#14b8a6", [
        "...aaaa.....", "..aaaaaaa...", ".aaa...aaaaa", "aaa.....aaa.", "............",
        "...aaaa.....", "..aaaaaaa...", ".aaa...aaaaa", "aaa.....aaa."]),
    # ---------- Tooling ----------
    "branch": ("#f05133", [
        ".aaa........", ".aaa....aaa.", ".aaa....aaa.", "..a.....aaa.", "..a.....a...",
        "..a....a....", "..a...a.....", "..aaaa......", "..a.........", ".aaa........",
        ".aaa........", ".aaa........"]),
    "gear": ("#3fb950", [
        ".....aa.....", ".a..aaaa..a.", ".aaaaaaaaaa.", "..aaaaaaaa..", "..aaa..aaa..",
        "aaaa....aaaa", "aaaa....aaaa", "..aaa..aaa..", "..aaaaaaaa..", ".aaaaaaaaaa.",
        ".a..aaaa..a.", ".....aa....."]),
    "containers": ("#2b8cff", [
        "....aaa.....", "....cac.....", "....aaa.....", ".aaa.aaa.aaa", ".cac.cac.cac",
        ".aaa.aaa.aaa", "............", "bbbbbbbbbbbb", ".bbbbbbbbbb.", "..bbbbbbbb.."]),
    "envelope": ("#ff8c42", [
        "aaaaaaaaaaaa", "abbaaaaaabba", "aabbaaaabbaa", "aaabbaabbaaa", "aaaabbbbaaaa",
        "aaaaaaaaaaaa", "aaaaaaaaaaaa", "aaaaaaaaaaaa"]),
    "hex_bolt": ("#3ecf8e", [
        "...aaaaaa...", ".aaaaaaaaaa.", "aaaaaaaaaaaa", "aaaaakaaaaaa", "aaaakkaaaaaa",
        "aaakkkkkaaaa", "aaaaaakkaaaa", "aaaaakkaaaaa", "aaaakaaaaaaa", "aaaaaaaaaaaa",
        ".aaaaaaaaaa.", "...aaaaaa..."]),
    # ---------- Languages ----------
    "python": ("#3776ab", [
        "aaaaaaaa....", "aaawaaaa....", "aaaaaaaa....", "aaaaaaaa....", "aaaayyyyyyyy",
        "aaaayyyyyyyy", "aaaayyyyyyyy", "aaaayyyyyyyy", "....yyyyykyy", "....yyyyyyyy",
        "....yyyyyyyy", "....yyyyyyyy"]),
    "js": ("#f7df1e", letter_square("JS", "k")),
    "ts": ("#3178c6", letter_square("TS", "w")),
    "table": ("#9aa7b8", [
        "cccccccccccc", "caaacaaacaac", "caaacaaacaac", "cccccccccccc", "caaacaaacaac",
        "caaacaaacaac", "cccccccccccc", "caaacaaacaac", "caaacaaacaac", "cccccccccccc"]),
    # ---------- Project art ----------
    "magnifier": ("#5aa9ff", [
        "..aaaaaa....", ".aaccccaa...", "aaccwwccaa..", "aacwccccaa..", "aaccccccaa..",
        "aaccccccaa..", ".aaccccaa...", "..aaaaaaa...", "......ooo...", ".......ooo..",
        "........ooo.", ".........oo."]),
    "cross": ("#4cd964", [
        "....aaaa....", "....aaaa....", "....aaaa....", "aaaaaaaaaaaa", "aaaaaaaaaaaa",
        "aaaaaaaaaaaa", "aaaaaaaaaaaa", "....aaaa....", "....aaaa....", "....aaaa...."]),
    "terminal": ("#5fe0a0", [
        "aaaaaaaaaaaa", "arryaaaaaaaa", "aaaaaaaaaaaa", "akkkkkkkkkka", "akgkkkkkkkka",
        "akkgkkkkkkka", "akgkkkwwkkka", "akkkkkkkkkka", "aaaaaaaaaaaa"]),
    "receipt": ("#f4efe2", [
        ".aaaaaaaaaa.", ".akkkkkkkka.", ".aaaaaaaaaa.", ".akkkkkkaaa.", ".akkkkkkkka.",
        ".aaaaaaaaaa.", ".akkkaakkka.", ".aaaaaaaaaa.", ".ayyyyyyyya.", ".aaaaaaaaaa.",
        "aa.aa.aa.aa."]),
    # ---------- Map ----------
    "check": ("#0e1f1b", [
        "..........aa", ".........aaa", "........aaa.", "a......aaa..", "aa....aaa...",
        "aaa..aaa....", ".aaaaaa.....", "..aaaa......", "...aa......."]),
    "play": ("#f4efe2", [
        ".aa.........", ".aaaa.......", ".aaaaaa.....", ".aaaaaaaa...", ".aaaaaaaaaa.",
        ".aaaaaaaa...", ".aaaaaa.....", ".aaaa.......", ".aa........."]),
    "skull": ("#f4efe2", [
        "..aaaaaaaa..", ".aaaaaaaaaa.", "aaaaaaaaaaaa", "aakkaaaakkaa", "aakkaaaakkaa",
        "aaaaaaaaaaaa", ".aaaakkaaaa.", "..aaaaaaaa..", "..aakaakaa..", "..aaaaaaaa.."]),
    # ---------- Game tiles (generic motifs, original art) ----------
    "gcard": ("#e5484d", [
        "..wwwwwwww..", ".wwwwwwwwww.", ".wrwwwwwwww.", ".wwwwwwwwww.", ".wwwrwwrwww.",
        ".wwrrrrrrww.", ".wwrrrrrrww.", ".wwwrrrrwww.", ".wwwwrrwwww.", ".wwwwwwwwww.", "..wwwwwwww.."]),
    "gspire": ("#6c8cff", [
        ".....aa.....", ".....aa.....", "....aaaa....", "....aaaa....", "...aaaaaa...",
        "...aakkaa...", "...aaaaaa...", "..aaaaaaaa..", "..aaakkaaa..", "..aaaaaaaa..",
        ".aaaaaaaaaa.", ".aaaaaaaaaa."]),
    "glantern": ("#b784ff", [
        "....aaaa....", "...a....a...", "..aaaaaaaa..", "..abbbbbba..", "..abyyyyba..",
        "..abyyyyba..", "..abyyyyba..", "..abbbbbba..", "..aaaaaaaa.."]),
    "grain": ("#4cc9f0", [
        "...aaaa.....", "..aaaaaaa...", ".aaaaaaaaaa.", "aaaaaaaaaaaa", ".aaaaaaaaaa.",
        "............", "..c..c..c...", "..c..c..c...", "...c..c..c.."]),
    "ghammer": ("#ffb02e", [
        ".aaaaaaaaaa.", "aaaaaaaaaaaa", "aaaaaaaaaaaa", "aaaaaaaaaaaa", ".aaaaaaaaaa.",
        "....oooo....", "....oooo....", "....oooo....", "....oooo....", "....oooo...."]),
    "gdagger": ("#ff7ac0", [
        ".....wb.....", ".....wb.....", ".....wb.....", ".....wb.....", ".....wb.....",
        ".....wb.....", "..aaaaaaaa..", ".....aa.....", ".....aa.....", "....aaaa...."]),
    "gshield": ("#ff8c42", [
        "aaaaaaaaaaaa", "aaaaaccaaaaa", "aaaaaccaaaaa", "aaccccccccaa", "aaccccccccaa",
        "aaaaaccaaaaa", ".aaaaccaaaa.", "..aaaccaaa..", "...aaccaa...", "....aaaa....", ".....aa....."]),
    "gclover": ("#5ad66f", [
        "..aa....aa..", ".aaaa..aaaa.", ".aaaaaaaaaa.", "..aaaaaaaa..", "..aaaaaaaa..",
        ".aaaaaaaaaa.", ".aaaa..aaaa.", "..aa....aa..", ".....bb.....", "....bb......", "...bb......."]),
}
