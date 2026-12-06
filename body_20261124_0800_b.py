# -*- coding: utf-8 -*-
"""2026-11-24 08:00 第二篇：紙漿模塑包裝（英文主稿，zh/fr/es/ja/ko 从英文翻译）"""

SLUG = "molded-pulp-packaging-apparel-guide.html"
CAT = {"zh": "包裝包材", "en": "Packaging", "fr": "Emballage",
       "es": "Embalaje", "ja": "包装資材", "ko": "포장 자재"}
TITLE = {
    "zh": "紙漿模塑包裝：甘蔗渣內襯的厚度、模具與成本 | TAGE",
    "en": "Molded Pulp Packaging for Apparel: Inserts, Thickness and Cost | TAGE",
    "fr": "Emballage en pâte moulée : calages, épaisseur et coût | TAGE",
    "es": "Embalaje de pulpa moldeada para prendas: calzos, espesor y coste | TAGE",
    "ja": "パルプモールド包装：成形パルプの厚み・金型・コスト | TAGE",
    "ko": "펄프 몰드 포장: 성형 펄프 인서트의 두께와 원가 | TAGE",
}
DESC = {
    "zh": "紙漿模塑包裝怎麼用在服裝上：濕壓與乾壓差異、1.5–3 mm 壁厚與承重、模具與起訂量、海運含水率控制，以及可堆肥宣稱該引哪個標準。",
    "en": "Molded pulp inserts for apparel: wet-press versus dry-press, 1.5 to 3 mm walls and load, tooling and MOQ, moisture in transit and EN 13432 claims.",
    "fr": "Calages en pâte moulée pour l'habillement : voie humide ou sèche, parois de 1,5 à 3 mm, outillage, quantité minimale, humidité en transit et EN 13432.",
    "es": "Calzos de pulpa moldeada para prendas: prensado en húmedo o en seco, paredes de 1,5 a 3 mm, utillaje, cantidad mínima, humedad en tránsito y EN 13432.",
    "ja": "アパレル向けパルプモールド。湿式と乾式の違い、1.5〜3 mm の肉厚と耐荷重、金型と最小ロット、海上輸送の含水率、EN 13432 の表示まで整理します。",
    "ko": "의류용 펄프 몰드 인서트: 습식과 건식 압축, 1.5~3 mm 벽두께와 하중, 금형과 최소 수량, 해상 운송 중 함수율, EN 13432 표시를 정리합니다.",
}
H1 = {
    "zh": "紙漿模塑包裝：為什麼一組模具決定這個方案划不划算",
    "en": "Molded Pulp Packaging: Why One Tool Decides Whether It Pays",
    "fr": "Emballage en pâte moulée : pourquoi un seul moule décide de la rentabilité",
    "es": "Embalaje de pulpa moldeada: por qué un solo molde decide la rentabilidad",
    "ja": "パルプモールド包装：金型 1 つで採算が決まる理由",
    "ko": "펄프 몰드 포장: 금형 하나가 채산성을 결정하는 이유",
}
DATE = {"zh": "泰閣包裝 · 更新於 2026年11月24日",
        "en": "By TAGE Packaging &nbsp;·&nbsp; Updated November 24, 2026",
        "fr": "Par TAGE Packaging &nbsp;·&nbsp; Mis à jour le 24 novembre 2026",
        "es": "Por TAGE Packaging &nbsp;·&nbsp; Actualizado el 24 de noviembre de 2026",
        "ja": "泰閣包装 · 2026年11月24日更新",
        "ko": "TAGE 패키징 · 2026년 11월 24일 업데이트"}


def d(zh, en, fr, es, ja, ko):
    return {"zh": zh, "en": en, "fr": fr, "es": es, "ja": ja, "ko": ko}


BLOCKS = [
    ("p", d(
        "紙漿模塑看起來是服裝包裝裡最容易的勝利：紙基、無塑、開箱時上相。然後模具報價寄到，專案就停在那裡。材料很普通——回收紙板或甘蔗渣漿——但製程本質上是把水和纖維一起壓成一個形狀，決定成本的那些數字活在模具裡，不在紙漿裡。這篇說明兩種成型路線、壁厚與承重、模具與起訂量、海運中的含水率，以及讓「可堆肥」這個宣稱站得住腳的認證用語。",
        "Molded pulp looks like the easy win of apparel packaging: paper-based, plastic-free and photogenic in an unboxing. Then the tooling quote arrives and the project stops. The material is ordinary — recycled board or sugarcane bagasse — but the process is water and fibre pressed into a shape, and the numbers that decide cost live in the tool, not in the pulp. This guide covers the two forming routes, wall thickness and load, tooling and minimum quantity, moisture in transit, and the certification wording that keeps a compostable claim legal.",
        "La pâte moulée semble la victoire facile de l'emballage textile : à base de papier, sans plastique, photogénique au déballage. Puis le devis d'outillage arrive et le projet s'arrête là. La matière est banale — carton recyclé ou bagasse de canne — mais le procédé consiste à presser de l'eau et des fibres dans une forme, et les chiffres qui décident du coût résident dans le moule, pas dans la pâte. Ce guide traite des deux voies de formage, de l'épaisseur des parois et de la charge, de l'outillage et de la quantité minimale, de l'humidité en transit et des mentions de certification qui rendent une allégation compostable défendable.",
        "La pulpa moldeada parece la victoria fácil del embalaje textil: base de papel, sin plástico y muy fotogénica al desembalar. Luego llega el presupuesto del utillaje y el proyecto se detiene. El material es corriente —cartón reciclado o bagazo de caña—, pero el proceso consiste en prensar agua y fibra dentro de una forma, y las cifras que deciden el coste viven en el molde, no en la pulpa. Esta guía trata las dos vías de conformado, el espesor de pared y la carga, el utillaje y la cantidad mínima, la humedad en tránsito y la redacción de certificación que sostiene una alegación de compostabilidad.",
        "パルプモールドは、アパレル包装で最も手軽な勝ち筋に見えます。紙ベースでプラスチックを使わず、開封時の写真映えもします。ところが金型の見積が届いたところで案件は止まります。材料はありふれたもの——再生板紙やサトウキビバガス——ですが、工程の本質は水と繊維を型に押し込むことであり、コストを決める数値はパルプではなく金型の側にあります。本稿では 2 つの成形方式、肉厚と耐荷重、金型と最小ロット、海上輸送中の含水率、そして「コンポスト可能」という表示を成立させる認証の文言を整理します。",
        "펄프 몰드는 의류 포장에서 가장 손쉬운 승리처럼 보입니다. 종이 기반이고 플라스틱이 없으며 개봉 사진도 잘 나옵니다. 그러다 금형 견적이 도착하면 프로젝트가 멈춥니다. 소재는 흔한 것—재생 판지나 사탕수수 버개스—이지만 공정의 본질은 물과 섬유를 형틀에 눌러 넣는 것이고, 원가를 결정하는 수치는 펄프가 아니라 금형 쪽에 있습니다. 이 글은 두 가지 성형 방식, 벽두께와 하중, 금형과 최소 수량, 해상 운송 중 함수율, 그리고 '컴포스트 가능' 표시를 성립시키는 인증 문구를 정리합니다.",
    )),

    ("h2", d("一、先選路線：濕壓還是乾壓",
             "1. Choose the Route First: Wet-Press or Dry-Press",
             "1. Choisir la voie d'abord : humide ou sèche",
             "1. Primero la vía: prensado en húmedo o en seco",
             "1. まず方式を選ぶ：湿式か乾式か",
             "1. 먼저 방식을 고른다: 습식이냐 건식이냐")),

    ("p", d(
        "濕壓（wet press）是在模具裡同時成型與壓榨脫水，成品表面較平滑、尺寸公差小、密度高，壁厚可以做到 1.5 mm，適合需要貼合外觀的禮盒內襯；代價是模具與烘乾能耗都高。乾壓（dry press，也叫熱壓成型纖維）先成型再熱壓定型，表面留有網紋、手感較粗，緩衝性反而更好，模具便宜，壁厚常落在 2.5–3.0 mm。",
        "Wet-press forms and squeezes the water out inside the tool. The result is a smoother surface, a tight dimensional tolerance, higher density, and walls down to 1.5 mm, which suits gift-box inserts that are seen up close. The price is higher tooling and drying energy. Dry-press, often called thermoformed fibre, forms the shape first and then presses it hot: the surface keeps a screen texture, the hand is coarser, cushioning is actually better, the tool is cheaper, and walls usually land between 2.5 mm and 3.0 mm.",
        "La voie humide forme et presse l'eau dans le moule. On obtient une surface plus lisse, une tolérance dimensionnelle serrée, une densité plus élevée et des parois jusqu'à 1,5 mm, ce qui convient aux calages de coffrets vus de près. Le prix à payer : outillage et énergie de séchage plus élevés. La voie sèche, souvent appelée fibre thermoformée, forme d'abord puis presse à chaud : la surface garde une trame, le toucher est plus rugueux, l'amortissement est en fait meilleur, le moule est moins cher et les parois se situent en général entre 2,5 mm et 3,0 mm.",
        "El prensado en húmedo conforma y exprime el agua dentro del molde. Se obtiene una superficie más lisa, una tolerancia dimensional estrecha, mayor densidad y paredes de hasta 1,5 mm, lo que encaja en calzos de estuche que se ven de cerca. El precio es un utillaje y un secado más caros. El prensado en seco, o fibra termoformada, conforma primero y prensa en caliente después: la superficie conserva una trama, el tacto es más áspero, el amortiguamiento es de hecho mejor, el molde cuesta menos y las paredes suelen quedar entre 2,5 mm y 3,0 mm.",
        "湿式（ウェットプレス）は型の中で成形と脱水を同時に行います。表面が滑らかで寸法公差が小さく、密度が高く、肉厚は 1.5 mm まで可能で、近くで見られるギフトボックスの内張りに向きます。代わりに金型と乾燥エネルギーが高くつきます。乾式（ドライプレス、熱成形ファイバー）はまず賦形し、その後で熱プレスします。表面に網目が残り、手触りは粗く、緩衝性はむしろ良く、金型は安く、肉厚はおおむね 2.5〜3.0 mm になります。",
        "습식 압축은 금형 안에서 성형과 탈수를 동시에 합니다. 표면이 매끄럽고 치수 공차가 작으며 밀도가 높고 벽두께를 1.5 mm까지 낮출 수 있어, 가까이에서 보는 기프트박스 인서트에 맞습니다. 대신 금형과 건조 에너지가 비쌉니다. 건식 압축(열성형 파이버)은 먼저 형태를 만들고 열간 프레스합니다. 표면에 망점이 남고 촉감이 거칠며 완충성은 오히려 좋고 금형이 저렴하며 벽두께는 보통 2.5~3.0 mm입니다.",
    )),

    ("callout", d(
        "分流的簡單判據：如果這個內襯會被顧客拿在手上近看、需要上色或貼合產品曲面，走濕壓；如果它的任務是保護與替代塑膠，走乾壓。用乾壓去做近看的精品內襯，永遠差一口氣；用濕壓去做緩衝件，則多付了不需要的模具費。",
        "A simple split: if the insert will be held and inspected by the customer, needs colour or has to follow a curved product surface, use wet-press. If its job is protection and replacing plastic, use dry-press. Dry-press will never quite look premium up close, and wet-press for a pure cushion overpays for tooling nobody sees.",
        "Partage simple : si le calage sera tenu et regardé par le client, doit être coloré ou épouser une surface courbe, prenez la voie humide. Si sa mission est de protéger et de remplacer le plastique, prenez la voie sèche. La voie sèche ne fera jamais haut de gamme de près, et la voie humide pour un simple amortisseur paie un outillage que personne ne voit.",
        "Reparto sencillo: si el cliente va a sostener y mirar el calzo, necesita color o debe seguir una superficie curva, use prensado en húmedo. Si su misión es proteger y sustituir plástico, use prensado en seco. El prensado en seco nunca parecerá premium de cerca, y el húmedo para un simple amortiguador paga un utillaje que nadie ve.",
        "見分け方は単純です。顧客が手に取って近くで見る、着色が必要、製品の曲面に沿わせるなら湿式。保護とプラスチック代替が目的なら乾式です。乾式は近くで見ると高級には見えず、湿式を単なる緩衝材に使うと誰も見ない金型に費用を払うことになります。",
        "구분은 단순합니다. 고객이 손에 들고 가까이 보는 인서트, 착색이 필요한 경우, 제품 곡면을 따라야 하는 경우는 습식입니다. 보호와 플라스틱 대체가 목적이면 건식입니다. 건식은 가까이서 고급으로 보이지 않고, 단순 완충재에 습식을 쓰면 아무도 보지 않는 금형에 비용을 치르는 셈입니다.",
    )),

    ("h2", d("二、壁厚、加強筋與承重",
             "2. Wall Thickness, Ribs and Load",
             "2. Épaisseur, nervures et charge",
             "2. Espesor, nervios y carga",
             "2. 肉厚・リブ・耐荷重",
             "2. 벽두께, 리브, 하중")),

    ("p", d(
        "壁厚不是越厚越好，而是與重量匹配。500 g 以下的輕件，1.5 mm 足夠；內襯類常用 2.0 mm；3–5 kg 的產品要 2.5–3.0 mm 並在受壓面加縱向加強筋。筋的作用是提高截面慣性矩，同樣用料下承重可以差兩倍以上。驗收別看厚度，看跌落：ISTA 1A 於單件包裝、ISTA 3A 於快遞包裹，各摔 10 次後開箱檢查產品與內襯的裂紋。",
        "Thickness is not a case of more is better; it has to match the load. Under 500 g, 1.5 mm is enough. Inserts usually run at 2.0 mm. A 3 to 5 kg product needs 2.5 to 3.0 mm with longitudinal ribs on the loaded face. Ribs raise the section's moment of inertia, and at equal material a ribbed wall can carry more than twice as much. Do not inspect thickness at acceptance, inspect the drop: ISTA 1A for a single package and ISTA 3A for a parcel, ten drops each, then open and check the product and the insert for cracks.",
        "L'épaisseur n'obéit pas à la règle du toujours plus : elle doit correspondre à la charge. Sous 500 g, 1,5 mm suffit. Pour les calages, on est généralement à 2,0 mm. Un produit de 3 à 5 kg demande 2,5 à 3,0 mm avec des nervures longitudinales sur la face chargée. Les nervures augmentent le moment d'inertie de la section : à matière égale, une paroi nervurée porte plus du double. À la réception, ne mesurez pas l'épaisseur, faites tomber le colis : ISTA 1A pour un emballage unitaire, ISTA 3A pour un colis express, dix chutes chacune, puis ouvrez et cherchez les fissures sur le produit et le calage.",
        "El espesor no obedece a la regla de cuanto más mejor: debe corresponder a la carga. Por debajo de 500 g, 1,5 mm basta. En calzos lo habitual es 2,0 mm. Un producto de 3 a 5 kg exige 2,5 a 3,0 mm con nervios longitudinales en la cara cargada. Los nervios aumentan el momento de inercia de la sección: con la misma materia, una pared nervada soporta más del doble. En la recepción no mida el espesor, deje caer el paquete: ISTA 1A para embalaje unitario, ISTA 3A para paquetería exprés, diez caídas cada uno, y después abra y busque fisuras en el producto y en el calzo.",
        "肉厚は厚ければよいわけではなく、重量に合わせます。500 g 以下の軽量品なら 1.5 mm で十分です。内張りは 2.0 mm が標準的。3〜5 kg の製品は 2.5〜3.0 mm とし、荷重面に縦リブを入れます。リブは断面二次モーメントを上げるので、同じ材料でも耐荷重が 2 倍以上変わります。検収では肉厚を測るのではなく落下で見ます。単品包装は ISTA 1A、宅配便は ISTA 3A で各 10 回落下させ、開封して製品と内張りの割れを確認します。",
        "벽두께는 두꺼울수록 좋은 것이 아니라 하중에 맞춰야 합니다. 500 g 이하 경량품은 1.5 mm로 충분합니다. 인서트는 보통 2.0 mm입니다. 3~5 kg 제품은 2.5~3.0 mm에 하중면 세로 리브를 넣습니다. 리브는 단면 2차 모멘트를 높이므로 같은 재료로도 하중 지지력이 두 배 이상 달라집니다. 검수에서는 두께를 재지 말고 낙하로 봅니다. 단품 포장은 ISTA 1A, 택배 포장은 ISTA 3A로 각 10회 낙하 후 개봉해 제품과 인서트의 균열을 확인합니다.",
    )),

    ("h2", d("三、模具與起訂量：真正的門檻",
             "3. Tooling and Minimum Quantity: The Real Barrier",
             "3. Outillage et quantité minimale : le vrai seuil",
             "3. Utillaje y cantidad mínima: la barrera real",
             "3. 金型と最小ロット：本当の関門",
             "3. 금형과 최소 수량: 진짜 장벽")),

    ("p", d(
        "紙漿模塑的模具分鋁模與樹脂模。鋁模精度高、壽命長，適合量產，但開模費高；樹脂模便宜、壽命短，用來打樣與小批量試銷。起訂量通常落在 3,000–10,000 件，取決於模具類型與結構複雜度——結構一改，模具就得重開，這也是為什麼內襯設計必須在打樣階段定死，而不是量產前再「微調」。模具費一律按結構與模具材質報價，沒有通用價目表。",
        "Molded pulp tooling comes as aluminium or resin. Aluminium holds tighter tolerances, lasts far longer and suits production, but the tool costs more. Resin is cheap and short-lived, which makes it the right choice for prototypes and small test runs. Minimum quantity usually lands between 3,000 and 10,000 pieces, depending on the tool type and how complex the geometry is. Change the geometry and the tool has to be cut again, which is why the insert design must be frozen at the sampling stage rather than fine-tuned just before production. Tooling is quoted per structure and per tool material; there is no general price list.",
        "L'outillage en pâte moulée est en aluminium ou en résine. L'aluminium tient des tolérances plus serrées et dure beaucoup plus longtemps, ce qui convient à la production, mais le moule coûte plus cher. La résine est bon marché et de courte durée : c'est le bon choix pour les prototypes et les petits essais. La quantité minimale se situe en général entre 3 000 et 10 000 pièces, selon le type de moule et la complexité de la géométrie. Changer la géométrie impose de retailler le moule : c'est pourquoi le dessin du calage doit être figé au stade de l'échantillon et non ajusté juste avant la production. L'outillage se chiffre au cas par cas, selon la structure et la matière du moule ; il n'existe pas de tarif général.",
        "El utillaje de pulpa moldeada es de aluminio o de resina. El aluminio mantiene tolerancias más estrechas y dura mucho más, lo que encaja en producción, pero el molde cuesta más. La resina es barata y de vida corta: la opción correcta para prototipos y pruebas pequeñas. La cantidad mínima suele situarse entre 3.000 y 10.000 piezas, según el tipo de molde y la complejidad de la geometría. Si cambia la geometría hay que recortar el molde otra vez, y por eso el diseño del calzo debe cerrarse en la fase de muestra y no ajustarse justo antes de producir. El utillaje se cotiza caso por caso, según estructura y material del molde; no existe una lista de precios general.",
        "パルプモールドの金型はアルミと樹脂の 2 種類です。アルミは公差が締まり寿命も長く量産向きですが、型代が高くなります。樹脂は安く寿命が短いため、試作や小ロットのテスト販売に向きます。最小ロットはおおむね 3,000〜10,000 個で、金型の種類と形状の複雑さで決まります。形状を変えれば型を掘り直すことになるため、内張りの設計は試作段階で確定させる必要があり、量産直前に微調整するものではありません。型代は形状と金型材質ごとの個別見積で、共通の価格表はありません。",
        "펄프 몰드 금형은 알루미늄과 수지 두 가지입니다. 알루미늄은 공차가 조밀하고 수명이 길어 양산에 맞지만 금형비가 비쌉니다. 수지는 저렴하고 수명이 짧아 시제품과 소량 테스트 판매에 적합합니다. 최소 수량은 보통 3,000~10,000개이며 금형 종류와 형상 복잡도에 따라 달라집니다. 형상을 바꾸면 금형을 다시 깎아야 하므로, 인서트 설계는 샘플 단계에서 확정해야 하고 양산 직전에 미세 조정해서는 안 됩니다. 금형비는 형상과 금형 재질별 개별 견적이며 공통 가격표는 없습니다.",
    )),

    ("h2", d("四、含水率與黴變：海運最容易忽略的一段",
             "4. Moisture and Mould: The Sea Freight Gap",
             "4. Humidité et moisissures : le point aveugle du transport maritime",
             "4. Humedad y moho: el punto ciego del transporte marítimo",
             "4. 含水率とカビ：海上輸送で最も見落とされる点",
             "4. 함수율과 곰팡이: 해상 운송에서 가장 놓치는 부분")),

    ("p", d(
        "紙漿模塑出廠含水率通常在 8–12%，濕壓件更高。一個 40 呎貨櫃在海上走 30–45 天，晝夜溫差會讓櫃內相對濕度反覆越過 80%，紙漿便開始吸濕，黴菌在第七到第十天就有條件生長。對策是組合拳：成品先充分乾燥再包裝、內襯外加 PE 袋並放乾燥劑、櫃內掛貨櫃乾燥劑、棧板離地至少 10 cm。只做其中一項，通常等於沒做。",
        "Molded pulp leaves the factory at 8 to 12 % moisture, and wet-press parts run higher. A 40-foot container spends 30 to 45 days at sea, and the day-night temperature swing pushes the relative humidity inside past 80 % repeatedly. The pulp starts absorbing water and mould has the conditions it needs by day seven to ten. The answer is a combination: dry the parts properly before packing, bag the inserts with a desiccant inside, hang container desiccants, and keep pallets at least 10 cm off the floor. Doing only one of these is usually the same as doing none.",
        "La pâte moulée sort d'usine à 8 à 12 % d'humidité, et les pièces en voie humide davantage. Un conteneur de 40 pieds passe 30 à 45 jours en mer, et l'écart jour-nuit fait franchir à plusieurs reprises 80 % d'humidité relative à l'intérieur. La pâte commence à absorber l'eau et les moisissures trouvent les conditions voulues dès le septième au dixième jour. La réponse est un combiné : sécher correctement avant conditionnement, ensacher les calages avec un dessiccant, suspendre des dessiccants de conteneur et poser les palettes à au moins 10 cm du plancher. N'en faire qu'un revient souvent à n'en faire aucun.",
        "La pulpa moldeada sale de fábrica con 8 a 12 % de humedad, y las piezas de prensado en húmedo con más. Un contenedor de 40 pies pasa de 30 a 45 días en el mar, y el salto térmico día-noche hace que la humedad relativa interior supere el 80 % una y otra vez. La pulpa empieza a absorber agua y el moho encuentra condiciones desde el séptimo al décimo día. La respuesta es combinada: secar bien antes de envasar, embolsar los calzos con desecante dentro, colgar desecantes de contenedor y dejar los palés a 10 cm del suelo como mínimo. Hacer solo una de estas cosas suele equivaler a no hacer ninguna.",
        "パルプモールドの出荷時含水率は通常 8〜12 %、湿式品はさらに高くなります。40 フィートコンテナは海上を 30〜45 日かけて移動し、昼夜の温度差で庫内の相対湿度が 80 % を繰り返し超えます。パルプは吸湿を始め、7〜10 日目にはカビが生育できる条件が整います。対策は組み合わせです。十分に乾燥させてから梱包する、内張りをポリ袋に入れて乾燥剤を同封する、コンテナ用乾燥剤を吊るす、パレットを床から 10 cm 以上離す。1 つだけでは、やらないのと同じことが多いです。",
        "펄프 몰드는 출하 시 함수율이 보통 8~12 %이고 습식 제품은 더 높습니다. 40피트 컨테이너는 해상에서 30~45일을 보내고, 주야 온도차로 내부 상대습도가 80 %를 반복해서 넘습니다. 펄프가 흡습을 시작하고 7~10일째에는 곰팡이가 자랄 조건이 갖춰집니다. 답은 조합입니다. 충분히 건조한 뒤 포장하고, 인서트를 비닐봉투에 넣어 건조제를 동봉하고, 컨테이너용 건조제를 걸고, 팔레트를 바닥에서 10 cm 이상 띄웁니다. 하나만 하면 하지 않은 것과 같은 경우가 많습니다.",
    )),

    ("h2", d("五、認證與宣稱：可堆肥不等於哪裡都能丟",
             "5. Certification and Claims: Compostable Is Not Compostable Anywhere",
             "5. Certification et allégations : compostable ne veut pas dire partout",
             "5. Certificación y alegaciones: compostable no significa en cualquier sitio",
             "5. 認証と表示：コンポスト可能はどこでも捨てられる意味ではない",
             "5. 인증과 표시: 컴포스트 가능이 아무 데나 버려도 된다는 뜻은 아니다")),

    ("p", d(
        "EN 13432 與 ASTM D6400 證明的是「工業堆肥條件下可降解」，測試環境約 58 °C、需在 180 天內達到規定降解率，與家庭堆肥是兩套認證。因此寫「100% 可分解」而不指明條件，在歐洲屬於高風險宣稱：歐盟包裝法規 (EU) 2025/40 已把包裝的可回收性與標示納入要求，各國對環境宣稱的審查也越來越嚴。實務做法是把條件寫清楚：工業堆肥、依 EN 13432、需送指定設施。這一欄會出現在包裝標示上，和纖維成分一樣，屬於需要法務過目的文字。",
        "EN 13432 and ASTM D6400 certify degradability under industrial composting conditions, at roughly 58 °C and within 180 days. Home composting is a separate certification. That makes an unqualified claim of 100 % biodegradable a high-risk statement in Europe: the EU packaging regulation (EU) 2025/40 now folds recyclability and labelling into its requirements, and national scrutiny of environmental claims keeps tightening. The practical approach is to state the conditions: industrially compostable, according to EN 13432, in a dedicated facility. This line appears on the packaging label, so like fibre content it is wording that legal should read.",
        "Les normes EN 13432 et ASTM D6400 attestent une dégradabilité en conditions de compostage industriel, autour de 58 °C et sous 180 jours. Le compostage domestique est une certification distincte. Une allégation de 100 % biodégradable sans précision est donc à haut risque en Europe : le règlement (UE) 2025/40 sur les emballages intègre désormais recyclabilité et marquage à ses exigences, et le contrôle des allégations environnementales se durcit. La bonne pratique est d'énoncer les conditions : compostable industriellement, selon EN 13432, en installation dédiée. Cette ligne figure sur le marquage de l'emballage : comme la composition, c'est un texte à faire relire avant impression, et le Code de la consommation sanctionne les allégations trompeuses.",
        "Las normas EN 13432 y ASTM D6400 certifican la degradabilidad en condiciones de compostaje industrial, a unos 58 °C y en 180 días. El compostaje doméstico es una certificación distinta. Por eso una alegación de 100 % biodegradable sin condiciones es de alto riesgo en Europa: el Reglamento (UE) 2025/40 sobre envases incorpora ya la reciclabilidad y el etiquetado a sus requisitos, y el control de las alegaciones ambientales se endurece. La práctica correcta es declarar las condiciones: compostable industrialmente, según EN 13432, en instalación específica. Esa línea aparece en el etiquetado del envase, así que es un texto que debe revisarse antes de imprimir; la Ley 7/2022 de residuos refuerza además el régimen de información obligatoria.",
        "EN 13432 と ASTM D6400 が証明するのは「工業コンポスト条件下で分解可能」という点で、試験環境は約 58 °C、180 日以内に所定の分解率に達することが条件です。家庭用コンポストは別の認証です。したがって条件を書かずに「100 % 生分解」と表示するのは、欧州では高リスクな主張になります。EU の包装規則 (EU) 2025/40 は再利用率と表示を要件に組み込み、各国の環境表示の審査も厳しくなっています。実務的には条件を明記します。工業コンポスト可能、EN 13432 に準拠、指定施設に搬入、という形です。この行は包装の表示義務に関わる文言であり、日本では景品表示法が誤解を招く環境表示を規制します。",
        "EN 13432와 ASTM D6400이 증명하는 것은 '산업 퇴비 조건에서 분해 가능'이라는 점이며, 시험 환경은 약 58 °C, 180일 이내 규정 분해율 달성이 조건입니다. 가정용 퇴비화는 별도 인증입니다. 따라서 조건 없이 '100 % 생분해'라고 표시하는 것은 유럽에서 고위험 주장입니다. EU 포장 규정 (EU) 2025/40은 재활용성과 표시를 요건에 포함했고 각국의 환경 표시 심사도 강화되고 있습니다. 실무적으로는 조건을 명시합니다. 산업 퇴비화 가능, EN 13432 준수, 지정 시설 반입. 이 문구는 포장 표시 의무와 직결되므로 인쇄 전 검토가 필요하며, 한국에서는 표시광고법이 오인을 유발하는 환경 관련 표시·광고를 규제합니다. 자원의 절약과 재활용촉진에 관한 법률에 따른 포장재 재질·구조 평가도 함께 확인해야 합니다.",
    )),

    ("h2", d("六、什麼時候值得用，什麼時候不值得",
             "6. When It Pays, and When It Does Not",
             "6. Quand c'est rentable, et quand ça ne l'est pas",
             "6. Cuándo compensa y cuándo no",
             "6. 使うべき場合と、使うべきでない場合",
             "6. 쓸 만한 경우와 그렇지 않은 경우")),

    ("p", d(
        "值得用的條件通常同時成立三項：年用量足以攤掉模具、原本的塑膠內襯有明確的替代理由（法規、品牌政策、客戶要求）、以及包裝本身就是賣點的一部分。不值得的情況也很清楚：單款少於 1,000 件、產品單價低於包裝成本的兩成、需要透明或極薄結構、還有款式改得比模具壽命快。評估時把模具費除以預估三年用量，再加單件成本，跟現有塑膠方案一起算，答案通常一眼就看得出來。",
        "It pays when three things are true at once: annual volume amortises the tool, the plastic insert has a real reason to go (regulation, brand policy, a customer requirement), and the packaging is part of the sell. It does not pay when a style runs under 1,000 pieces, when the pack cost exceeds a fifth of the product's unit cost, when the design needs to be transparent or extremely thin, or when styles change faster than the tool's life. Divide the tooling cost by the expected three-year volume, add the unit price and compare it with the plastic option; the answer is usually obvious.",
        "C'est rentable quand trois conditions sont réunies : le volume annuel amortit l'outillage, le calage plastique a une vraie raison de disparaître (réglementation, politique de marque, exigence client) et l'emballage fait partie de l'argument de vente. Ce ne l'est pas quand une référence tourne sous 1 000 pièces, quand le coût d'emballage dépasse un cinquième du prix de l'article, quand il faut du transparent ou de l'extrêmement fin, ou quand les modèles changent plus vite que la durée de vie du moule. Divisez l'outillage par le volume prévu sur trois ans, ajoutez le prix unitaire et comparez à la solution plastique : la réponse est en général évidente.",
        "Compensa cuando coinciden tres cosas: el volumen anual amortiza el utillaje, el calzo de plástico tiene una razón real para desaparecer (normativa, política de marca, exigencia del cliente) y el embalaje forma parte del argumento de venta. No compensa cuando una referencia va por debajo de 1.000 piezas, cuando el coste de embalaje supera un quinto del precio del artículo, cuando se necesita transparencia o espesor mínimo, o cuando los modelos cambian más rápido que la vida del molde. Divida el utillaje entre el volumen previsto a tres años, sume el precio unitario y compárelo con la opción de plástico: la respuesta suele ser evidente.",
        "3 つの条件が同時に成り立つと採算が合います。年間数量で金型を償却できる、プラスチック内張りを外す明確な理由がある（法規、ブランド方針、顧客要求）、包装自体が売りになっている。逆に合わないのは、1 スタイル 1,000 個未満、包装コストが製品単価の 2 割を超える、透明や極薄が必要、モデル変更が金型寿命より速い場合です。金型費を 3 年分の想定数量で割り、単価を足してプラスチック案と並べれば、答えはたいてい一目で分かります。",
        "세 가지가 동시에 성립할 때 채산성이 있습니다. 연간 수량이 금형을 상각하고, 플라스틱 인서트를 없앨 명확한 이유(규제, 브랜드 정책, 고객 요구)가 있고, 포장 자체가 판매 포인트의 일부일 때입니다. 반대로 1개 스타일이 1,000개 미만이거나, 포장 원가가 제품 단가의 20 %를 넘거나, 투명이나 극박이 필요하거나, 스타일 변경이 금형 수명보다 빠르면 맞지 않습니다. 금형비를 3년 예상 수량으로 나누고 단가를 더해 기존 플라스틱 안과 비교하면 답은 대개 한눈에 보입니다.",
    )),
]

RELATED = [
    {"slug": "eu-ppwr-packaging-compliance.html",
     "zh": "歐盟包裝法規 PPWR 怎麼合規", "en": "EU PPWR packaging compliance", "fr": "Conformité au règlement PPWR",
     "es": "Cumplimiento del Reglamento PPWR", "ja": "EU 包装規則 PPWR の対応", "ko": "EU PPWR 포장 규정 대응"},
    {"slug": "apparel-packaging-recyclability-guide.html",
     "zh": "服裝包裝的可回收性怎麼算", "en": "Apparel packaging recyclability", "fr": "Recyclabilité des emballages textiles",
     "es": "Reciclabilidad del embalaje textil", "ja": "アパレル包装の再利用率", "ko": "의류 포장 재활용성"},
    {"slug": "garment-packaging-inserts.html",
     "zh": "服裝包裝內襯怎麼選", "en": "Choosing garment packaging inserts", "fr": "Choisir les calages d'emballage",
     "es": "Elegir calzos de embalaje", "ja": "包装内張りの選び方", "ko": "포장 인서트 선택"},
]

CTA_P = d("手上有正在評估的內襯結構？把產品尺寸、重量與預估年用量發給我們，我們會先判斷乾壓還是濕壓更划算，再談模具。",
          "Have an insert under evaluation? Send the product dimensions, weight and expected annual volume, and we will tell you whether dry-press or wet-press pays before we quote a tool.",
          "Un calage en cours d'évaluation ? Envoyez les dimensions, le poids et le volume annuel prévu : nous indiquerons si la voie sèche ou humide est rentable avant de chiffrer un moule.",
          "¿Tiene un calzo en evaluación? Envíe medidas, peso y volumen anual previsto: diremos si compensa el prensado en seco o en húmedo antes de cotizar un molde.",
          "検討中の内張りがある場合は、製品寸法・重量・年間想定数量をお送りください。金型を見積もる前に、乾式と湿式のどちらが採算に合うかを判断します。",
          "검토 중인 인서트가 있다면 제품 치수, 무게, 예상 연간 수량을 보내주세요. 금형 견적 전에 건식과 습식 중 어느 쪽이 유리한지 먼저 판단해 드립니다.")

CTA_BTN = d("取得報價", "Request a quote", "Demander un devis", "Solicitar cotización", "見積もりを依頼", "견적 요청")
