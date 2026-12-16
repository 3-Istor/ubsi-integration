"""Construit explorer/dist/index.html à partir du modèle YAML (source unique)."""
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))
from harness.check import load, ROOT
import yaml
m = load()
q = yaml.safe_load((ROOT/"model/questions.yaml").read_text(encoding="utf-8"))
t = yaml.safe_load((ROOT/"model/technologies.yaml").read_text(encoding="utf-8"))["technologies"]
ix = {s["id"]: i for i, s in enumerate(m["states"])}
kind = {"apigee": "api", "kafka": "evt", "talend": "etl", "none": "db", "oidc-saml": "idp"}
POS = json.loads((ROOT/"explorer/positions.json").read_text())
D = {
 "S": [s["name"] for s in m["states"]], "stateTxt": [s["description"] for s in m["states"]],
 "N": [dict(id=a["id"], l=a["name"], x=POS[a["id"]][0], y=POS[a["id"]][1], s=[ix[s] for s in a["states"]], d=a["role"], **({"mw": 1} if a["kind"] == "middleware" else {})) for a in m["applications"]],
 "E": [[f["from"], f["to"], kind[f["tech"]], f["data"], [ix[s] for s in f["states"]]] for f in m["flows"]],
 "FN": [[f["domain"], f["function"], f["current"], f["target"], f["open_question"] or ""] for f in m["functions"]],
 "DT": [[d["object"], d["current_masters"], d["target_master"], d["consumers"], d["transport"], d["gdpr"]] for d in m["data_objects"]],
 "T": [dict(n=x["name"], f=x["family"], k=x["category"], r=x["role"], fx=x["functions"], pro=x["strengths"], con=x["pitfalls"], **({"nw": x["news"]} if x.get("news") else {})) for x in t],
 "P": [[p["pattern"], p["here"]] for p in q["patterns"]],
 "Q": [[x["id"], x["question"], x["hint"]] for x in q["think_first"]],
 "PR": [[x["question"], x["why"]] for x in q["for_professor"]],
 "hard": [[x["title"], x["text"]] for x in q["difficulties"]],
}
html = (ROOT/"explorer/template.html").read_text(encoding="utf-8").replace("/*__DATA__*/null", json.dumps(D, ensure_ascii=False).replace("</", "<\\/"))
out = ROOT/"explorer/dist/index.html"; out.parent.mkdir(exist_ok=True); out.write_text(html, encoding="utf-8")
print("écrit", out.relative_to(ROOT))
