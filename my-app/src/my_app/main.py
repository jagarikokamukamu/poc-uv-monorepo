# my-app/src/my_app/main.py
import typer
from my_lib.logic import create_message  # ライブラリからロジックをインポート


# Typerアプリの初期化
app = typer.Typer(
    help="My awesome UV CLI tool.",
    add_completion=False 
)


@app.command()
def greet(
    name: str = typer.Argument(..., help="挨拶したい相手の名前"),
    shout: bool = typer.Option(False, "--shout", "-s", help="大声で叫ぶかどうか")
):
    """
    指定した名前に挨拶をします。
    """
    # ライブラリの関数を呼び出す
    result = create_message(name, shout=shout)
    
    # 結果を表示
    color = typer.colors.GREEN if not shout else typer.colors.BRIGHT_MAGENTA
    typer.secho(result, fg=color, bold=shout)


if __name__ == "__main__":
    app()
