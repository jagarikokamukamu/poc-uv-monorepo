import typer
from my_lib.config import load_config
from my_lib.logic import create_message

# メインのアプリ（ルートコマンド）
app = typer.Typer(
    help="指定した名前に挨拶する。", add_completion=False, invoke_without_command=True
)

# サブコマンドのグループ（userコマンド用）
user_app = typer.Typer(help="ユーザー関連の操作を行います。")

# メインアプリに「user」グループを登録
app.add_typer(user_app, name="user")


@app.callback()
def main(
    ctx: typer.Context,
    name: str = typer.Option(None, help="挨拶したい相手の名前"),
    config: str = typer.Option("config.yaml", help="設定ファイルのパス")
):
    """My-app のメインエントリポイント。

    サブコマンドが指定されない場合、挨拶処理を実行します。
    """
    # サブコマンドが指定されていないか確認
    if ctx.invoked_subcommand is None:
        cfg = load_config(config)
        final_name = name or cfg.get("default_name", "User")
        typer.echo(create_message(final_name))


@user_app.command()
def add(username: str):
    """ユーザーを追加する"""
    typer.echo(f"ユーザー '{username}' を追加しました！（嘘）")


@user_app.command()
def list():
    """ユーザー一覧を表示する"""
    typer.echo("登録ユーザー: Alice, Bob, Charlie")


if __name__ == "__main__":
    app()
