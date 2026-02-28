# my-app/src/my_app/main.py
import typer
from my_lib.config import load_config  # 設定読み込みを追加
from my_lib.logic import create_message

app = typer.Typer(help="Configurable UV CLI tool.", add_completion=False)

@app.command()
def greet(
    name: str = typer.Option(None, help="名前（未指定なら設定ファイルから読み込み）"),
    config: str = typer.Option("config.yaml", help="設定ファイルのパス")
):
    # 1. 設定ファイルを読み込む
    cfg = load_config(config)
    
    # 2. 引数がなければ設定ファイルの値を使う
    final_name = name or cfg.get("default_name", "User")
    final_shout = cfg.get("shout", False)
    
    # 3. ロジック実行
    result = create_message(final_name, shout=final_shout)
    typer.echo(result)
