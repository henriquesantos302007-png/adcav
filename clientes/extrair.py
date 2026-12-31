"""Descarrega negócios reais da Overture Maps (dados abertos) para uma zona.

Uso: python3 extrair.py saida.parquet [oeste sul este norte]
Por omissão: Grande Lisboa + Margem Sul + Setúbal.
"""
import re, sys, urllib.request
from concurrent.futures import ThreadPoolExecutor
import pyarrow as pa, pyarrow.parquet as pq, pyarrow.fs as fs, pyarrow.compute as pc

BASE = "https://overturemaps-us-west-2.s3.us-west-2.amazonaws.com/"
saida = sys.argv[1]
O, S, E, N = map(float, sys.argv[2:6]) if len(sys.argv) > 5 else (-9.50, 38.40, -8.80, 38.95)

def listar(q):
    return urllib.request.urlopen(BASE + "?list-type=2&" + q, timeout=30).read().decode()

rel = sorted(re.findall(r"release/[\d\-.]+/", listar("prefix=release/&delimiter=/")))[-1]
chaves = re.findall(r"<Key>([^<]+\.parquet)</Key>", listar(f"prefix={rel}theme=places/type=place/"))
s3 = fs.S3FileSystem(anonymous=True, region="us-west-2")
print(rel, len(chaves), "ficheiros")

def ler(ch):
    f = pq.ParquetFile(s3.open_input_file("overturemaps-us-west-2/" + ch))
    md = f.metadata
    ix = {md.row_group(0).column(i).path_in_schema: i for i in range(md.num_columns)}
    bons = []
    for g in range(md.num_row_groups):
        r = md.row_group(g)
        e = {k: r.column(ix["bbox." + k]).statistics for k in ("xmin", "xmax", "ymin", "ymax")}
        if e["xmin"].min <= E and e["xmax"].max >= O and e["ymin"].min <= N and e["ymax"].max >= S:
            bons.append(g)
    if not bons:
        return None
    cols = [c for c in f.schema_arrow.names if c != "geometry"]
    t = f.read_row_groups(bons, columns=cols)
    b = t["bbox"]
    x, y = pc.struct_field(b, "xmin"), pc.struct_field(b, "ymin")
    m = pc.and_(pc.and_(pc.greater_equal(x, O), pc.less_equal(x, E)),
                pc.and_(pc.greater_equal(y, S), pc.less_equal(y, N)))
    return t.filter(m)

with ThreadPoolExecutor(4) as ex:
    ts = [t for t in ex.map(ler, chaves) if t is not None]
t = pa.concat_tables(ts)
pq.write_table(t, saida)
print(t.num_rows, "negócios ->", saida)
