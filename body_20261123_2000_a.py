# -*- coding: utf-8 -*-
"""2026-11-23 20:00 第一篇：防水服裝貼條（英文主稿，zh/fr/es/ja/ko 从英文翻译）"""

SLUG = "seam-sealing-tape-waterproof-guide.html"
CAT = {"zh": "防水輔料", "en": "Waterproof Trims", "fr": "Accessoires imperméables",
       "es": "Accesorios impermeables", "ja": "防水副資材", "ko": "방수 부자재"}
TITLE = {
    "zh": "防水服裝貼條：寬度、材質與驗收方法 | TAGE",
    "en": "Seam Sealing Tape for Waterproof Garments: Widths, Types and Testing | TAGE",
    "fr": "Bande de scellage pour vêtements imperméables : largeurs, types et essais | TAGE",
    "es": "Cinta de sellado para prendas impermeables: anchos, tipos y ensayos | TAGE",
    "ja": "防水ウェアのシームテープ：幅・材質・試験方法 | TAGE",
    "ko": "방수 의류 심테이프: 폭, 소재, 시험 방법 | TAGE",
}
DESC = {
    "zh": "防水服裝貼條怎麼選：18–25 mm 寬度、PU 與 PVC 膜差異、熱風與熱楔參數、儲存水解風險，以及靜水壓與洗後保持率的驗收標準。",
    "en": "Seam sealing tape for waterproof garments: 18 to 25 mm widths, PU and PVC film, hot air and hot wedge settings, storage life and hydrostatic tests to specify.",
    "fr": "Bande de scellage pour vêtements imperméables : largeurs de 18 à 25 mm, film PU ou PVC, réglages air chaud, durée de vie et valeurs d'essai.",
    "es": "Cinta de sellado para prendas impermeables: anchos de 18 a 25 mm, film PU o PVC, ajustes de aire caliente y valores de ensayo hidrostático.",
    "ja": "防水ウェアのシームテープ：18〜25 mm の幅、PU と PVC の違い、ホットエア設定、保管寿命、耐水度試験の基準値を整理します。",
    "ko": "방수 의류 심테이프: 18~25 mm 폭, PU와 PVC 필름 차이, 핫에어 설정, 보관 수명, 내수압 시험 기준값을 정리합니다.",
}
H1 = {
    "zh": "防水服裝貼條：為什麼十萬毫米面料還是會漏水",
    "en": "Seam Sealing Tape: Why a 10,000 mm Fabric Still Leaks",
    "fr": "Bande de scellage : pourquoi un tissu 10 000 mm fuit encore",
    "es": "Cinta de sellado: por qué un tejido de 10.000 mm sigue filtrando",
    "ja": "シームテープ：10,000 mm の生地が漏れる理由",
    "ko": "심테이프: 10,000 mm 원단이 새는 이유",
}
DATE = {"zh": "泰閣包裝 · 更新於 2026年11月23日",
        "en": "By TAGE Packaging &nbsp;·&nbsp; Updated November 23, 2026",
        "fr": "Par TAGE Packaging &nbsp;·&nbsp; Mis à jour le 23 novembre 2026",
        "es": "Por TAGE Packaging &nbsp;·&nbsp; Actualizado el 23 de noviembre de 2026",
        "ja": "泰閣包装 · 2026年11月23日更新",
        "ko": "TAGE 패키징 · 2026년 11월 23일 업데이트"}

L = ["zh", "en", "fr", "es", "ja", "ko"]


def d(zh, en, fr, es, ja, ko):
    return {"zh": zh, "en": en, "fr": fr, "es": es, "ja": ja, "ko": ko}


BLOCKS = [
    ("p", d(
        "一件標稱 10,000 mm 靜水壓的衝鋒衣，仍會在袖窿縫線處漏水。面料沒問題，縫線沒被封住。貼條是防水服裝最便宜的一環，也是最容易省錯的一環：它按米計價、藏在裡面看不見、貼完才驗，而失敗總在穿著三小時後發生。這篇說明貼條的寬度與膜材怎麼定、熱風與熱楔兩種貼合方式差在哪、儲存的膜為什麼會水解，以及驗收時該向供應商要哪幾個數字。",
        "A shell rated at 10,000 mm hydrostatic head will still leak at the armhole seam. The fabric is fine; the seam was never sealed. Tape is the cheapest part of a waterproof garment and the easiest to get wrong: it is sold by the metre, it sits where nobody looks, it is verified after the fact, and it fails three hours into a walk. This guide covers how to set tape width and film, how hot air and hot wedge taping differ, why stored tape hydrolyses, and which numbers to demand at inspection.",
        "Une veste annoncée à 10 000 mm de colonne d'eau fuit quand même à la couture d'emmanchure. Le tissu est bon ; la couture n'a jamais été scellée. La bande de scellage est la pièce la moins chère d'un vêtement imperméable et la plus facile à rater : vendue au mètre, placée là où personne ne regarde, vérifiée après coup, et défaillante au bout de trois heures de marche. Ce guide traite du choix de largeur et de film, de la différence entre air chaud et coin chauffant, de l'hydrolyse au stockage et des valeurs à exiger au contrôle.",
        "Una prenda anunciada con 10.000 mm de columna de agua sigue filtrando por la costura de la sisa. El tejido está bien; la costura nunca se selló. La cinta de sellado es la pieza más barata de una prenda impermeable y la más fácil de arruinar: se vende por metros, va donde nadie mira, se verifica a posteriori y falla a las tres horas de camino. Esta guía explica cómo fijar ancho y film, en qué se diferencian el aire caliente y la cuña caliente, por qué la cinta almacenada se hidroliza y qué cifras exigir en la inspección.",
        "10,000 mm の耐水圧をうたうシェルでも、袖ぐりの縫い目から水は入ります。生地は正常で、縫い目がシールされていないだけです。シームテープは防水ウェアで最も安い部品であり、最も失敗しやすい部品でもあります。メートル単位で売られ、外から見えず、貼った後にしか検証でき、しかも失敗は歩き始めて3時間後に現れます。本稿では幅とフィルムの決め方、ホットエアとホットウェッジの違い、保管中の加水分解、検査で求めるべき数値を整理します。",
        "10,000 mm 내수압을 표방한 셸도 진동 둘레 솔기에서 물이 샙니다. 원단은 정상이고 솔기가 실링되지 않았을 뿐입니다. 심테이프는 방수 의류에서 가장 저렴한 부품이자 가장 틀리기 쉬운 부품입니다. 미터 단위로 팔리고, 겉으로 보이지 않으며, 붙인 뒤에야 검증되고, 실패는 걷기 시작한 지 세 시간 뒤에 나타납니다. 이 글은 폭과 필름을 정하는 법, 핫에어와 핫웨지의 차이, 보관 중 가수분해, 검사에서 요구할 수치를 정리합니다.",
    )),

    ("h2", d("一、水不是從面料進來的", "1. The Water Does Not Come Through the Fabric",
             "1. L'eau ne passe pas par le tissu", "1. El agua no entra por el tejido",
             "1. 水は生地から入らない", "1. 물은 원단으로 들어오지 않는다")),

    ("p", d(
        "水從針孔進來。90 號針在布上留下約 1.0–1.2 mm 的通道，一件外套的每條縫線有上千個。縫線洗後吸水膨脹，會堵住一部分空隙——所以新衣服第一次淋雨往往不漏，第二季才開始滲，這也是很多品牌認為「貼條是多餘的」的原因。實測 10,000 mm 面料：未貼條的包縫在縫線處通常掉到 800–1,500 mm，平縫（flatlock）掉到 2,000–3,000 mm。貼條要做的，就是把面料自己的數字補回來。",
        "Water comes through the needle holes. A metric size 90 needle leaves a channel about 1.0 to 1.2 mm across, and every seam on a jacket holds a thousand of them. The thread swells when it gets wet and closes part of the gap, which is why a new jacket often survives its first rain and starts leaking in its second season, and why so many brands conclude that tape is optional. Measured on a 10,000 mm fabric, an untaped overlocked seam drops to 800 to 1,500 mm at the stitch line and a flatlock seam to 2,000 to 3,000 mm. Tape exists to restore the fabric's own figure.",
        "L'eau passe par les trous d'aiguille. Une aiguille métrique 90 laisse un canal d'environ 1,0 à 1,2 mm, et chaque couture d'une veste en compte un millier. Le fil gonfle à l'humidité et ferme une partie du jeu : c'est pourquoi une veste neuve résiste souvent à sa première pluie et fuit à sa deuxième saison, et pourquoi tant de marques concluent que la bande est facultative. Mesuré sur un tissu 10 000 mm, une couture surjetée non scellée tombe à 800–1 500 mm sur la ligne de piqûre, une couture rabattue à 2 000–3 000 mm. La bande sert à retrouver la valeur du tissu.",
        "El agua entra por los agujeros de aguja. Una aguja métrica 90 deja un canal de 1,0 a 1,2 mm y cada costura de una chaqueta contiene mil de ellos. El hilo se hincha con la humedad y cierra parte del hueco: por eso una prenda nueva aguanta a menudo su primera lluvia y filtra en la segunda temporada, y por eso muchas marcas concluyen que la cinta es opcional. Medido sobre un tejido de 10.000 mm, una costura overlock sin sellar baja a 800–1.500 mm en la línea de puntada y una costura plana a 2.000–3.000 mm. La cinta existe para recuperar la cifra del tejido.",
        "水は針穴から入ります。メートル法 90 番の針は約 1.0〜1.2 mm の穴を残し、ジャケットの縫い目一本に千個単位で並びます。糸は水分で膨らんで隙間の一部を埋めるため、新品は最初の雨を凌げても2シーズン目に滲み始めます。だから多くのブランドがテープは任意だと誤解します。10,000 mm の生地で実測すると、テープなしのオーバーロックは縫い目で 800〜1,500 mm、フラットロックは 2,000〜3,000 mm まで落ちます。テープは生地本来の数値を取り戻すための部品です。",
        "물은 바늘 구멍으로 들어옵니다. 메트릭 90호 바늘은 약 1.0~1.2 mm 통로를 남기고, 재킷의 솔기 하나에 그 구멍이 천 개 단위로 있습니다. 실은 수분에 부풀어 틈의 일부를 메우기 때문에 새 옷이 첫 비는 견디고 두 번째 시즌에 새기 시작합니다. 그래서 많은 브랜드가 테이프를 선택 사항으로 오해합니다. 10,000 mm 원단에서 측정하면 테이프가 없는 오버록 솔기는 800~1,500 mm, 플랫록 솔기는 2,000~3,000 mm까지 떨어집니다. 테이프는 원단 자체의 수치를 되찾는 부품입니다.",
    )),

    ("p", d(
        "針距是取捨。每 3 cm 由 12 針加到 16 針，縫強約升 10%，洞多三分之一；防水結構通常停在每 3 cm 10–12 針，配細針與加撚線。不論選哪一種，貼條都必須蓋住全部針孔，並在兩側各留 3–5 mm 乾淨布面——寬度就是這樣算出來的，不是憑習慣挑的。",
        "Stitch density is a trade-off. Going from 12 to 16 stitches per 3 cm raises seam strength by roughly ten percent and adds a third more holes, so waterproof constructions usually settle at 10 to 12 per 3 cm with a fine needle and a bonded thread. Whatever you choose, the tape must cover every hole plus three to five millimetres of clean fabric on each side. Width is calculated from that, not chosen by habit.",
        "La densité de piqûre est un compromis. Passer de 12 à 16 points par 3 cm augmente la résistance d'environ 10 % et ajoute un tiers de trous : les montages imperméables restent à 10–12 points par 3 cm avec une aiguille fine et un fil retors. Quel que soit le choix, la bande doit couvrir tous les trous plus trois à cinq millimètres de tissu propre de chaque côté. La largeur se calcule ainsi, elle ne se choisit pas par habitude.",
        "La densidad de puntada es un compromiso. Pasar de 12 a 16 puntadas por 3 cm sube la resistencia un 10 % y añade un tercio más de agujeros, así que los montajes impermeables se quedan en 10–12 por 3 cm con aguja fina e hilo retorcido. Elija lo que elija, la cinta debe cubrir todos los agujeros más tres a cinco milímetros de tejido limpio a cada lado. El ancho se calcula así, no se elige por costumbre.",
        "縫い目密度は取引条件です。3 cm あたり 12 針から 16 針に増やすと縫い目強度は約10%上がりますが、穴は3分の1増えます。防水構成では細い針と加撚糸で 3 cm あたり 10〜12 針に落ち着きます。いずれにせよテープはすべての針穴と、両側 3〜5 mm のきれいな生地を覆う必要があります。幅はそこから計算するもので、習慣で選ぶものではありません。",
        "봉제 밀도는 절충입니다. 3 cm당 12바늘에서 16바늘로 늘리면 솔기 강도는 약 10% 오르지만 구멍은 3분의 1 늘어납니다. 방수 구조는 보통 가는 바늘과 연사로 3 cm당 10~12바늘에 맞춥니다. 어느 쪽이든 테이프는 모든 바늘 구멍과 양쪽 3~5 mm의 깨끗한 원단을 덮어야 합니다. 폭은 여기서 계산되는 것이지 관성으로 고르는 값이 아닙니다.",
    )),

    ("h2", d("二、三種結構，兩台機器", "2. Three Constructions, Two Machines",
             "2. Trois structures, deux machines", "2. Tres estructuras, dos máquinas",
             "2. 3つの構造と2種類の機械", "2. 세 가지 구조와 두 가지 기계")),

    ("p", d(
        "貼條是依膜與膠定義的，不是依品牌。兩層貼條是聚氨酯（PU）膜，單面或雙面帶熱活化膠，18 mm 起。三層貼條中間加針織或網布骨架，讓肩、帽這類高應力縫線維持強度——這也是為什麼帽縫的 25 mm 與側縫的 25 mm 不是同一個產品。PVC 貼條只該用在 PVC 塗層布上：貼在 PU 複合布上能撐一週，第一次冷水洗後就脫開。",
        "Tape is defined by its film and its adhesive, not by its brand. Two-layer tape is a polyurethane film with a heat-activated adhesive on one or both faces, from 18 mm up. Three-layer tape adds a knit or scrim core so seams on shoulders and hoods keep their strength, which is why 25 mm on a hood seam is not the same product as 25 mm on a side seam. PVC tape belongs on PVC-coated fabric only: applied to a PU laminate it will hold for a week and let go in the first cold wash.",
        "La bande se définit par son film et son adhésif, pas par sa marque. La bande deux couches est un film polyuréthane avec un adhésif thermocollant sur une ou deux faces, à partir de 18 mm. La bande trois couches ajoute une âme tricotée ou un voile pour que les coutures d'épaule et de capuche gardent leur résistance : c'est pourquoi 25 mm sur une capuche n'est pas le même produit que 25 mm sur une couture de côté. Le PVC ne convient qu'aux tissus enduits PVC : posé sur un complexe PU, il tient une semaine et lâche au premier lavage froid.",
        "La cinta se define por su film y su adhesivo, no por la marca. La de dos capas es un film de poliuretano con adhesivo termoactivable en una o dos caras, desde 18 mm. La de tres capas añade un núcleo tricotado o una malla para que las costuras de hombro y capucha conserven resistencia: por eso 25 mm en una capucha no es el mismo producto que 25 mm en una costura lateral. El PVC solo va sobre tejido con recubrimiento de PVC: aplicado sobre un laminado PU aguanta una semana y se suelta en el primer lavado frío.",
        "テープはブランドではなくフィルムと接着剤で定義されます。2層テープは片面または両面に熱活性接着剤を持つポリウレタン（PU）フィルムで、18 mm から。3層テープは中間にニットやスクリムを入れて、肩やフードの高応力縫い目でも強度を保ちます。フードの 25 mm と脇の 25 mm が同じ製品ではない理由です。PVC テープは PVC コーティング生地専用で、PU ラミネートに貼ると一週間もって最初の冷水洗濯で外れます。",
        "테이프는 브랜드가 아니라 필름과 접착제로 정의됩니다. 2층 테이프는 한쪽 또는 양면에 열활성 접착제를 가진 폴리우레탄(PU) 필름이며 18 mm부터 시작합니다. 3층 테이프는 중간에 니트나 스크림을 넣어 어깨와 후드 같은 고응력 솔기에서 강도를 유지합니다. 후드의 25 mm와 옆선의 25 mm가 다른 제품인 이유입니다. PVC 테이프는 PVC 코팅 원단 전용이며, PU 라미네이트에 붙이면 일주일을 버티고 첫 냉수 세탁에서 떨어집니다.",
    )),

    ("ul", [
        d("兩層 PU 貼條 18–20 mm：輕量殼層、袖縫與側縫，最薄也最貼曲線。",
          "Two-layer PU tape, 18 to 20 mm: light shells, sleeve and side seams, thinnest and best at following a curve.",
          "Bande PU deux couches 18–20 mm : vestes légères, coutures d'emmanchure et de côté, la plus fine et la meilleure sur les courbes.",
          "Cinta PU de dos capas 18–20 mm: prendas ligeras, costuras de manga y costado, la más fina y la que mejor sigue una curva.",
          "2層 PU テープ 18〜20 mm：軽量シェル、袖と脇の縫い目向け。最も薄く、曲線に追従します。",
          "2층 PU 테이프 18~20 mm: 경량 셸, 소매와 옆선 솔기. 가장 얇고 곡선을 잘 따릅니다."),
        d("三層加骨架貼條 22–25 mm：肩、帽、褲襠等高應力位置，抗剝離明顯較好。",
          "Three-layer reinforced tape, 22 to 25 mm: shoulders, hood, crotch and other high-stress seams, with clearly better peel resistance.",
          "Bande trois couches renforcée 22–25 mm : épaules, capuche, entrejambe, avec une résistance au pelage nettement meilleure.",
          "Cinta reforzada de tres capas 22–25 mm: hombros, capucha, entrepierna, con resistencia al pelado claramente mejor.",
          "3層補強テープ 22〜25 mm：肩、フード、股下など高応力部。耐剥離性が明らかに向上します。",
          "3층 보강 테이프 22~25 mm: 어깨, 후드, 밑위 등 고응력 부위. 박리 저항이 확실히 좋습니다."),
        d("熱活化膠帶（需機器）：貼合力最持久，耐洗 25 次以上仍能保持。",
          "Heat-activated tape (machine required): the most durable bond, still holding beyond 25 washes.",
          "Bande thermocollante (machine requise) : la liaison la plus durable, encore tenue au-delà de 25 lavages.",
          "Cinta termoactivable (requiere máquina): la unión más duradera, aún firme por encima de 25 lavados.",
          "熱活性テープ（機械必須）：最も耐久性の高い接着で、25回洗濯後も保持します。",
          "열활성 테이프(기계 필요): 가장 오래가는 접착으로 25회 세탁 후에도 유지됩니다."),
        d("壓敏膠帶：現場修補與小單可用，但耐洗差，別用在量產主縫。",
          "Pressure-sensitive tape: fine for field repairs and tiny runs, weak in the wash, never on a bulk main seam.",
          "Bande adhésive pression : utile en réparation et très petite série, faible au lavage, jamais sur une couture principale de série.",
          "Cinta sensible a la presión: válida para reparaciones y series mínimas, débil al lavado, nunca en una costura principal de producción.",
          "感圧テープ：現場補修や極小ロット向け。洗濯に弱く、量産の主縫い目には使いません。",
          "감압 테이프: 현장 보수와 극소량에 적합. 세탁에 약해 양산 주 솔기에는 쓰지 않습니다."),
    ]),

    ("p", d(
        "施工靠兩台機器。熱風貼合以 350–450 °C 的熱風吹向縫線，再以 4–8 m/min 的速度滾壓貼條；它是 PU 複合布的預設方案，因為熱源不直接接觸膜面。熱楔貼合讓加熱楔塊在布與貼條之間以 380–450 °C 通過，適合較厚的三層貼條與厚重布，但容錯極低：機器一停，楔塊就在複合布上留下燙痕，再貼也蓋不住。兩種都要求縫線平整、乾燥——潮的縫線是貼條六週後從兩端翹起的頭號原因。",
        "Two machines do the work. Hot air taping blows air at 350 to 450 °C onto the seam and rolls the tape down at 4 to 8 m/min; it is the default for PU laminates because the heat source never touches the film directly. Hot wedge taping runs a heated wedge between fabric and tape at 380 to 450 °C and suits heavier three-layer tape and thick fabrics, but it is far less forgiving: stop the machine and the wedge burns a mark into the laminate that no re-tape will hide. Both need a flat, dry seam. A damp seam is the single most common reason a tape lifts at both ends six weeks later.",
        "Deux machines font le travail. Le collage à air chaud projette de l'air à 350–450 °C sur la couture et applique la bande à 4–8 m/min : c'est la solution par défaut des complexes PU, la source de chaleur ne touchant jamais le film. Le collage au coin chauffant fait passer un coin à 380–450 °C entre tissu et bande ; il convient aux bandes trois couches épaisses et aux tissus lourds, mais il pardonne peu : arrêtez la machine et le coin brûle une marque que nul recollage ne cachera. Les deux exigent une couture plane et sèche. Une couture humide est la première cause de bande qui se décolle aux extrémités six semaines plus tard.",
        "Trabajan dos máquinas. El pegado por aire caliente lanza aire a 350–450 °C sobre la costura y aplica la cinta a 4–8 m/min; es la opción por defecto en laminados PU porque la fuente de calor nunca toca el film. El pegado por cuña caliente hace pasar una cuña a 380–450 °C entre tejido y cinta y sirve para cintas de tres capas gruesas y tejidos pesados, pero perdona poco: si se detiene la máquina, la cuña quema una marca que ningún re-encintado oculta. Ambas exigen costura plana y seca. Una costura húmeda es la primera causa de que la cinta se despegue en los extremos seis semanas después.",
        "作業は2種類の機械で行います。ホットエアは 350〜450 °C の熱風を縫い目に当て、4〜8 m/min でテープを圧着します。熱源がフィルムに触れないため PU ラミネートの標準手段です。ホットウェッジは 380〜450 °C の加熱ウェッジを生地とテープの間に通し、厚手の3層テープや厚地に向きますが、許容度は低い。機械を止めればウェッジが焼き跡を残し、貼り直しても隠せません。どちらも縫い目が平坦で乾いていることが前提です。湿った縫い目は、6週間後に両端から浮く最大の原因です。",
        "작업은 두 기계로 합니다. 핫에어는 350~450 °C 열풍을 솔기에 쏘고 4~8 m/min로 테이프를 압착합니다. 열원이 필름에 닿지 않아 PU 라미네이트의 기본 방식입니다. 핫웨지는 380~450 °C 가열 웨지를 원단과 테이프 사이로 통과시키며 두꺼운 3층 테이프와 두꺼운 원단에 적합하지만 관용도가 낮습니다. 기계를 멈추면 웨지가 눌린 자국을 남기고 다시 붙여도 가려지지 않습니다. 둘 다 솔기가 평평하고 건조해야 합니다. 젖은 솔기는 6주 뒤 양 끝이 들뜨는 가장 흔한 원인입니다.",
    )),

    ("h2", d("三、定義一張貼條的五個數字", "3. The Five Numbers That Define a Tape",
             "3. Les cinq chiffres qui définissent une bande", "3. Las cinco cifras que definen una cinta",
             "3. テープを決める5つの数値", "3. 테이프를 정의하는 다섯 가지 수치")),

    ("table", {
        "head": [
            d("項目", "Item", "Poste", "Concepto", "項目", "항목"),
            d("典型值", "Typical value", "Valeur courante", "Valor habitual", "一般的な値", "일반 값"),
            d("怎麼定", "How to set it", "Comment le fixer", "Cómo fijarlo", "決め方", "정하는 법"),
        ],
        "rows": [
            [d("寬度", "Width", "Largeur", "Ancho", "幅", "폭"),
             d("18、20、22、25 mm", "18, 20, 22, 25 mm", "18, 20, 22, 25 mm", "18, 20, 22, 25 mm",
               "18・20・22・25 mm", "18, 20, 22, 25 mm"),
             d("縫份寬度加兩側各覆蓋 3–5 mm 布面", "Seam allowance plus 3 to 5 mm of fabric on each side",
               "Valeur de couture plus 3 à 5 mm de tissu de chaque côté",
               "Margen de costura más 3 a 5 mm de tejido a cada lado",
               "縫い代に両側 3〜5 mm の生地を加えた幅", "시접에 양쪽 3~5 mm 원단을 더한 폭")],
            [d("膜厚", "Film thickness", "Épaisseur du film", "Espesor del film", "フィルム厚", "필름 두께"),
             d("0.08–0.15 mm", "0.08 to 0.15 mm", "0,08 à 0,15 mm", "0,08 a 0,15 mm", "0.08〜0.15 mm", "0.08~0.15 mm"),
             d("磨損區取厚端；過厚無法貼合急彎", "Thick end for abrasion zones; too thick will not follow a tight curve",
               "Le plus épais pour les zones d'abrasion ; trop épais, il ne suit pas une courbe serrée",
               "El extremo grueso para zonas de abrasión; demasiado grueso no sigue una curva cerrada",
               "摩耗部は厚め。厚すぎると急カーブに追従しない", "마모 부위는 두꺼운 쪽. 너무 두꺼우면 급한 곡선을 따르지 못함")],
            [d("膠量", "Adhesive coat weight", "Grammage d'adhésif", "Gramaje de adhesivo", "接着剤塗布量", "접착제 도포량"),
             d("60–120 g/m²", "60 to 120 g/m²", "60 à 120 g/m²", "60 a 120 g/m²", "60〜120 g/m²", "60~120 g/m²"),
             d("低於 60 g/m² 通常在三次洗滌後翹邊", "Below 60 g/m² the tape usually lifts after three washes",
               "Sous 60 g/m², la bande se décolle en général après trois lavages",
               "Por debajo de 60 g/m² la cinta suele levantarse a los tres lavados",
               "60 g/m² 未満は3回の洗濯で浮くことが多い", "60 g/m² 미만은 세 번 세탁 후 들뜨는 경우가 많음")],
            [d("剝離強度", "Peel strength", "Résistance au pelage", "Resistencia al pelado", "剥離強度", "박리 강도"),
             d("≥3 N/cm，洗前與五次洗後", "At least 3 N/cm, before and after five washes",
               "Au moins 3 N/cm, avant et après cinq lavages",
               "Al menos 3 N/cm, antes y después de cinco lavados",
               "3 N/cm 以上（洗濯前と5回洗濯後）", "3 N/cm 이상(세탁 전과 5회 세탁 후)"),
             d("在自己的布上測，不要用供應商樣布報告", "Test on your own fabric, not on the supplier's sample card",
               "Tester sur votre tissu, pas sur la carte d'échantillons du fournisseur",
               "Ensaya sobre tu propio tejido, no sobre la carta del proveedor",
               "自社の生地で試験する（供給元の見本帳の報告書では不可）", "자사 원단으로 시험(공급사 샘플북 성적서는 불가)")],
            [d("色差", "Colour", "Couleur", "Color", "色", "색상"),
             d("與面料同色或刻意撞色", "Matched to the shell or deliberately contrasting",
               "Assorti au tissu ou volontairement contrasté", "Igual al tejido o con contraste deliberado",
               "身頃と同色、または意図的なコントラスト", "겉감과 동일 색 또는 의도적 대비색"),
             d("淺色貼淺色布會把縫線畫出來", "A light tape on a light shell draws the seam in",
               "Une bande claire sur tissu clair dessine la couture",
               "Una cinta clara sobre tejido claro dibuja la costura",
               "淡色テープを淡色地に貼ると縫い目が浮き出る", "밝은 테이프를 밝은 원단에 쓰면 솔기가 드러남")],
        ],
    }),

    ("h2", d("四、參數、測試與洗標", "4. Settings, Tests and the Care Label",
             "4. Réglages, essais et étiquette d'entretien", "4. Ajustes, ensayos y etiqueta de cuidado",
             "4. 設定・試験・洗濯表示", "4. 설정, 시험, 취급 표시")),

    ("p", d(
        "驗收是三項測試，不是一項。貼條縫線的靜水壓，洗前與洗後各一次，洗滌條件照洗標寫的溫度做五次；外表面的沾水評級；以及貼條兩端的剝離測試——所有失效都從兩端開始。標準要寫進訂單，否則實驗室會挑對自己有利的那一項：歐洲 EN ISO 811 與 EN 343，美國 AATCC 127，中國 GB/T 4744，日本 JIS L 1092，韓國 KS K 0594。只給面料數字、不給貼條縫線數字的規格書，是行銷文件，不是技術文件。",
        "Acceptance is three tests, not one. Hydrostatic pressure on the taped seam before and after five washes at the temperature printed on your care label; a spray rating on the outside face; and a peel test at the tape ends, which is where every failure begins. Name the standard in the order, or the lab will pick the friendlier one: EN ISO 811 and EN 343 in Europe, AATCC 127 in the United States, GB/T 4744 in China, JIS L 1092 in Japan, KS K 0594 in Korea. A specification that quotes the fabric and not the taped seam is a marketing document, not a technical one.",
        "La réception repose sur trois essais, pas un. La pression hydrostatique sur la couture scellée, avant et après cinq lavages à la température indiquée sur l'étiquette d'entretien ; l'indice de résistance aux projections sur la face extérieure ; et un essai de pelage aux extrémités de la bande, là où tout commence. Nommez la norme dans la commande, sinon le laboratoire choisira la plus favorable : EN ISO 811 et EN 343 en Europe, AATCC 127 aux États-Unis, GB/T 4744 en Chine, JIS L 1092 au Japon, KS K 0594 en Corée. Une spécification qui cite le tissu sans la couture scellée est un document marketing, pas technique.",
        "La aceptación son tres ensayos, no uno. Presión hidrostática sobre la costura sellada antes y después de cinco lavados a la temperatura de la etiqueta de cuidado; índice de repelencia al agua en la cara exterior; y ensayo de pelado en los extremos de la cinta, donde empieza todo fallo. Nombra la norma en el pedido o el laboratorio elegirá la más favorable: EN ISO 811 y EN 343 en Europa, AATCC 127 en Estados Unidos, GB/T 4744 en China, JIS L 1092 en Japón, KS K 0594 en Corea. Una especificación que cita el tejido y no la costura sellada es un documento comercial, no técnico.",
        "受け入れは3つの試験で判断します。洗濯表示に記載した温度で5回洗濯する前後のシーム部分の耐水圧、外表面の撥水度、そしてすべての不具合が始まるテープ端部の剥離試験です。規格は発注書に明記してください。明記しないと検査機関は有利な方を選びます。欧州は EN ISO 811 と EN 343、米国は AATCC 127、中国は GB/T 4744、日本は JIS L 1092、韓国は KS K 0594。生地の数値だけを書きシームの数値を書かない仕様書は、技術文書ではなく販促文書です。",
        "합격 판정은 시험 세 가지입니다. 취급 표시에 적힌 온도로 5회 세탁하기 전후의 심 솔기 내수압, 겉면의 발수 등급, 그리고 모든 불량이 시작되는 테이프 끝단의 박리 시험입니다. 규격은 발주서에 명기하십시오. 명기하지 않으면 시험기관이 유리한 쪽을 고릅니다. 유럽은 EN ISO 811과 EN 343, 미국은 AATCC 127, 중국은 GB/T 4744, 일본은 JIS L 1092, 한국은 KS K 0594입니다. 원단 수치만 적고 심 솔기 수치를 빠뜨린 사양서는 기술 문서가 아니라 홍보 문서입니다.",
    )),

    ("p", d(
        "洗標比多數品牌以為的更重要。依歐盟法規 (EU) 1007/2011，纖維成分必須標示，洗護符號依 EN ISO 3758；貼條服裝必須標不可熨燙，因為 150 °C 的熨斗會把膠重新熔掉、壓進膜裡。若服裝宣稱防潑水，洗標還應註明處理在面料表面、需要時得重新活化，否則第一批客訴會附著一張濕肩的照片。",
        "The care label matters more than most brands expect. Under EU regulation 1007/2011 the fibre composition has to be stated, and the care symbols follow EN ISO 3758; a taped garment needs the do-not-iron symbol, because an iron at 150 °C re-melts the adhesive and drives it into the film. If the garment claims water repellency, the label should also say the finish sits on the face fabric and needs reactivation from time to time, or the first complaints will arrive with a photograph of a wet shoulder.",
        "L'étiquette d'entretien compte plus que beaucoup de marques ne le pensent. Selon le règlement (UE) 1007/2011, la composition en fibres doit être indiquée et les symboles d'entretien suivent l'EN ISO 3758 ; un vêtement scellé exige le symbole ne pas repasser, car un fer à 150 °C refond l'adhésif et l'enfonce dans le film. Si le vêtement revendique un déperlant, l'étiquetage doit préciser que le traitement est sur le tissu extérieur et qu'il faut le réactiver, sinon les premières réclamations arriveront avec une photo d'épaule mouillée.",
        "La etiqueta de cuidado importa más de lo que muchas marcas suponen. Según el Reglamento (UE) 1007/2011 hay que declarar la composición de fibras y los símbolos de cuidado siguen la EN ISO 3758; una prenda sellada necesita el símbolo de no planchar, porque una plancha a 150 °C vuelve a fundir el adhesivo y lo mete en el film. Si la prenda declara repelencia al agua, el etiquetado debe indicar que el acabado está en el tejido exterior y que hay que reactivarlo, o las primeras quejas llegarán con una foto de hombro mojado.",
        "洗濯表示は多くのブランドが思う以上に重要です。EU 規則 1007/2011 により繊維組成の表示が義務づけられ、取扱い記号は EN ISO 3758 に従います。シームテープを使う衣料にはアイロン不可の表示が必要です。150 °C のアイロンは接着剤を再溶融させフィルムに押し込みます。撥水をうたうなら、加工は表生地にあり再活性化が必要だと洗濯表示に明記してください。そうしないと最初のクレームは濡れた肩の写真付きで届きます。",
        "취급 표시는 대부분의 브랜드가 생각하는 것보다 중요합니다. EU 규정 1007/2011에 따라 섬유 조성을 표시해야 하고 취급 기호는 EN ISO 3758을 따릅니다. 심테이프 의류에는 다림질 금지 표시가 필요합니다. 150 °C 다리미는 접착제를 다시 녹여 필름 안으로 밀어 넣습니다. 발수를 표방한다면 마감이 겉감에 있고 재활성화가 필요하다는 점을 취급 표시에 적어야 합니다. 그렇지 않으면 첫 불만은 젖은 어깨 사진과 함께 옵니다.",
    )),

    ("callout", d(
        "<strong>PU 貼條會水解。</strong>存放在悶熱潮濕的備料間，貼條在貼上前就已經掉強度——多數廠商標示自生產日起 12 個月，前提是 25 °C 以下、相對濕度 60% 以下。開封的捲材要塞回密封袋並保留乾燥劑，舊料先用。",
        "<strong>PU tape hydrolyses in storage.</strong> A roll kept in a hot, damp stockroom loses peel strength before it is ever applied — most makers quote twelve months from production, and that assumes storage below 25 °C and 60 percent relative humidity. Opened rolls go back into a sealed bag with the desiccant, and old stock is used first.",
        "<strong>La bande PU s'hydrolyse au stockage.</strong> Un rouleau gardé dans un magasin chaud et humide perd de la résistance avant même d'être posé : la plupart des fabricants annoncent douze mois à compter de la production, à condition de stocker sous 25 °C et 60 pour cent d'humidité relative. Les rouleaux ouverts retournent dans un sachet scellé avec le dessiccant, et le stock ancien part en premier.",
        "<strong>La cinta PU se hidroliza almacenada.</strong> Un rollo guardado en un almacén caluroso y húmedo pierde resistencia antes de aplicarse: la mayoría de fabricantes declara doce meses desde producción, siempre que se almacene por debajo de 25 °C y 60 por ciento de humedad relativa. Los rollos abiertos vuelven a una bolsa sellada con desecante y el stock antiguo sale primero.",
        "<strong>PU テープは保管中に加水分解します。</strong>暑く湿った資材庫に置いたロールは、貼る前から剥離強度を失います。多くのメーカーは製造から12か月と表示し、25 °C 以下・相対湿度 60% 以下での保管が前提です。開封したロールは乾燥剤とともに密封袋へ戻し、古い在庫から使います。",
        "<strong>PU 테이프는 보관 중 가수분해됩니다.</strong> 덥고 습한 자재 창고에 둔 롤은 붙이기 전에 이미 박리 강도를 잃습니다. 대부분 제조사는 생산일로부터 12개월을 표시하며 25 °C 이하, 상대습도 60% 이하 보관이 전제입니다. 개봉한 롤은 건조제와 함께 밀봉 봉투에 넣고 오래된 재고부터 씁니다.",
    )),

    ("h2", d("五、採購：按米、按卷、按色批", "5. Buying: Per Metre, Per Roll, Per Dye Lot",
             "5. Acheter : au mètre, au rouleau, par bain", "5. Comprar: por metro, por rollo, por partida",
             "5. 購買：メートル・ロール・色ロット単位", "5. 구매: 미터, 롤, 염색 로트 단위")),

    ("p", d(
        "貼條按米報價，通常以 100 或 200 m 一卷計，每個顏色有最低量。現貨色十到十五天出貨；與面料對色要開染批，二十到二十五天。用量按縫線長度乘 1.15 估（兩端損耗與不良），並且要與面料同批下單——撞色貼條一旦對不上，整櫃每一件都是可見缺陷。貼條本身在服裝成本裡是很小一行，被退的一櫃不是。",
        "Tape is quoted per metre, usually per 100 or 200 m roll, with a minimum per colour. Stock colours ship in ten to fifteen days; a colour matched to your shell needs a dye lot and takes twenty to twenty-five. Plan consumption at seam length times 1.15 for ends and rejects, and order the tape with the shell fabric rather than after it, because a contrasting tape that misses the shell is a visible defect on every unit in the container. Tape is a small line in the garment cost. A rejected container is not.",
        "La bande se chiffre au mètre, en rouleaux de 100 ou 200 m, avec un minimum par couleur. Les coloris de stock partent en dix à quinze jours ; un assortiment au tissu exige un bain et prend vingt à vingt-cinq jours. Prévoyez la consommation au mètre linéaire de couture multiplié par 1,15 pour les extrémités et les rebuts, et commandez la bande avec le tissu, pas après : une bande contrastée qui rate le tissu est un défaut visible sur chaque pièce du conteneur. La bande est une petite ligne du coût. Un conteneur refusé ne l'est pas.",
        "La cinta se cotiza por metro, normalmente en rollos de 100 o 200 m, con un mínimo por color. Los colores de stock salen en diez a quince días; un color igualado al tejido exige partida de teñido y toma veinte a veinticinco. Calcula el consumo como longitud de costura por 1,15 para extremos y rechazos, y pide la cinta junto con el tejido, no después: una cinta de contraste que no iguala el tejido es un defecto visible en cada unidad del contenedor. La cinta es una línea pequeña del coste. Un contenedor rechazado no lo es.",
        "テープはメートル単価で、通常 100 m または 200 m 巻、色ごとに最小量があります。在庫色は10〜15日、生地に合わせる色は染ロットが必要で20〜25日です。使用量は縫い目長×1.15（端部ロスと不良）で見積もり、テープは生地と同時に発注してください。コントラストテープが身頃と合わないと、コンテナ内の全枚が目視不良になります。テープは衣料コストの小さな一行ですが、返品されたコンテナはそうではありません。",
        "테이프는 미터 단가로, 보통 100 m 또는 200 m 롤 단위이며 색상별 최소량이 있습니다. 재고 색은 10~15일, 겉감에 맞춘 색은 염색 로트가 필요해 20~25일 걸립니다. 사용량은 솔기 길이 × 1.15(끝단 로스와 불량)로 잡고, 테이프는 겉감과 함께 발주하십시오. 대비색 테이프가 겉감과 맞지 않으면 컨테이너의 모든 벌이 육안 불량이 됩니다. 테이프는 의류 원가의 작은 한 줄이지만, 반품된 컨테이너는 그렇지 않습니다.",
    )),

    ("h2", d("相關文章", "Related Articles", "Articles connexes", "Artículos relacionados",
             "関連記事", "관련 글")),
]

RELATED = [
    {"slug": "index.html",
     "zh": "輔料 FAQ 全部文章", "en": "All trims FAQ articles", "fr": "Tous les articles FAQ",
     "es": "Todos los artículos de la FAQ", "ja": "副資材 FAQ の記事一覧", "ko": "부자재 FAQ 전체 글"},
    {"slug": "rainwear-waterproof-garment-trims-guide.html",
     "zh": "防水外套的輔料配置", "en": "Trims for rainwear and shells", "fr": "Accessoires pour imperméables",
     "es": "Accesorios para impermeables", "ja": "レインウェアの副資材構成", "ko": "레인웨어 부자재 구성"},
    {"slug": "pfas-restrictions-apparel-trims-guide.html",
     "zh": "PFAS 限制與防水整理", "en": "PFAS restrictions and water repellency", "fr": "Restrictions PFAS et déperlance",
     "es": "Restricciones PFAS y repelencia", "ja": "PFAS 規制と撥水加工", "ko": "PFAS 규제와 발수 가공"},
    {"slug": "trim-test-report-reading-guide.html",
     "zh": "怎麼讀一份輔料檢測報告", "en": "How to read a trims test report", "fr": "Lire un rapport d'essai",
     "es": "Cómo leer un informe de ensayo", "ja": "副資材の試験報告書の読み方", "ko": "부자재 시험성적서 읽는 법"},
]

CTA_P = d("需要以您的面料測試貼條剝離與洗後靜水壓嗎？",
          "Want tape peel and post-wash hydrostatic tested on your own fabric?",
          "Besoin d'essais de pelage et de pression hydrostatique après lavage sur votre tissu ?",
          "¿Quieres ensayos de pelado e hidrostático tras lavado sobre tu propio tejido?",
          "お客様の生地で剥離試験と洗濯後耐水圧を測定しますか。",
          "고객사 원단으로 박리 시험과 세탁 후 내수압을 측정해 드릴까요?")

CTA_BTN = d("索取貼條樣品與測試方案 →", "Request tape samples and a test plan →",
            "Demander des échantillons et un plan d'essai →", "Solicitar muestras y un plan de ensayo →",
            "テープ見本と試験方案を依頼 →", "테이프 샘플과 시험 계획 요청 →")
