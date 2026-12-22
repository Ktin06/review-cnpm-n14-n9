from lib import *
with sync_playwright() as pw:
    b=pw.chromium.launch(channel="chrome",headless=True); c=U(b,"coordinator01"); p=c.go("/inventory")
    p.get_by_text("kho-hn-01 · Kho Trung tâm Hà Nội").first.click(); p.wait_for_timeout(800)
    bs=[x for x in p.locator("button,select").all_inner_texts()]; print(bs)
    p.locator("select").filter(has_text="sp-keyboard-k2").first.select_option(label="sp-keyboard-k2 · Bàn phím cơ Keychron K2"); p.wait_for_timeout(800)
    print(p.locator("button").all_inner_texts()[-4:]); p.get_by_role("button",name="biến động").or_(p.get_by_role("button",name="lịch sử")).first.click(); p.wait_for_timeout(1500)
    print([t for t in p.locator("text=Người thực hiện").all_inner_texts()][:4])
    c.shot("F-UR04-lich-su-ton-uuid"); b.close()
