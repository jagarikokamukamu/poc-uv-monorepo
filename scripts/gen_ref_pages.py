from pathlib import Path
import mkdocs_gen_files
import yaml

# 対象とするプロジェクトディレクトリ
with open("mkdocs.yml", "r", encoding="utf-8") as f:
    config = yaml.safe_load(f)

# pluginsの中から gen-files の設定を探す
gen_files_config = next(p for p in config["plugins"] if isinstance(p, dict) and "gen-files" in p)["gen-files"]
projects = gen_files_config["project_paths"]

nav = mkdocs_gen_files.Nav()

for project in projects:
    # 構造: project/src/package/*.py を想定
    src_path = Path(project) / "src"
    
    # srcディレクトリが存在しない場合はスキップ
    if not src_path.exists():
        continue

    for path in sorted(src_path.rglob("*.py")):
        # モジュールとしての相対パス (例: my_app/main.py)
        module_rel_path = path.relative_to(src_path).with_suffix("")
        
        # ドキュメントとしての相対パス (例: my-app/my_app/main.md)
        # SUMMARY.md から見た相対パスにするため、project 名を含める
        doc_rel_path = Path(project) / path.relative_to(src_path).with_suffix(".md")
        
        # 実際に生成されるファイルのフルパス (docs/reference/my-app/my_app/main.md)
        full_doc_path = Path("reference", doc_rel_path)

        parts = list(module_rel_path.parts)

        # __init__.py などの処理
        if parts[-1] == "__init__":
            parts = parts[:-1]
            doc_rel_path = doc_rel_path.with_name("index.md")
            full_doc_path = full_doc_path.with_name("index.md")
        elif parts[-1] == "__main__":
            continue
        
        if not parts:  # 空のリスト（ルートの__init__など）対策
            continue

        # ナビゲーションへの登録
        # project名を除いてパッケージ名のみで階層を作る
        nav_parts = parts
        nav[tuple(nav_parts)] = doc_rel_path.as_posix()

        # 仮想Markdownの書き出し
        with mkdocs_gen_files.open(full_doc_path, "w") as fd:
            # mkdocstrings に渡す識別子 (例: my_app.main)
            identifier = ".".join(parts)
            fd.write(f"::: {identifier}")

        mkdocs_gen_files.set_edit_path(full_doc_path, path)

# reference/SUMMARY.md を作成
with mkdocs_gen_files.open("reference/SUMMARY.md", "w") as nav_file:
    nav_file.writelines(nav.build_literate_nav())
