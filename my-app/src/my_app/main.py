"""my-app のエントリポイント。

typer を使った CLI アプリケーションで、以下の機能を持ちます:

* ルートコマンド `greet` – 名前を受け取って挨拶を出力する
* サブコマンド `user add` – ユーザー追加（ダミー）
* サブコマンド `user list` – 登録ユーザー一覧表示（ダミー）

設定ファイルからデフォルト名を読み込んだり、サブコマンドの
有無をコンテキストで判定したりする処理を含みます。

"""

import typer
from my_lib.config import load_config
from my_lib.logic import create_message

# メインのアプリ（ルートコマンド）
app = typer.Typer(help="my-appは指定した名前に挨拶するツールです。", add_completion=False)

# サブコマンドのグループ（userコマンド用）
user_app = typer.Typer(help="ユーザー関連の操作を行います。")

# メインアプリに「user」グループを登録
app.add_typer(user_app, name="user")


@app.command()
def greet(
    ctx: typer.Context,
    name: str = typer.Option(None, help="挨拶したい相手の名前"),
    config: str = typer.Option("config.yaml", help="設定ファイルのパス")
):
    """指定した名前に挨拶します。

    Args:
        ctx (typer.Context): 呼び出し元のコンテキスト。サブコマンドの有無を
            確認するために使います。
        name (str): 挨拶する相手の名前。オプション。指定がなければ設定ファイル
            の `default_name` または `"User"` が使われます。
        config (str): 設定ファイルのパス。デフォルトは `"config.yaml"`。

    Returns:
        None: メッセージを標準出力に表示するのみで、値は返しません。

    """
    # サブコマンドが指定されていないか確認
    if ctx.invoked_subcommand is None:
        cfg = load_config(config)
        final_name = name or cfg.get("default_name", "User")
        typer.echo(create_message(final_name))


@user_app.command()
def add(username: str):
    """ユーザーを追加するコマンド。

    Args:
        username (str): 追加するユーザー名。

    Returns:
        None: 画面にメッセージを表示するだけです。

    """
    typer.echo(f"ユーザー '{username}' を追加しました！（嘘）")


@user_app.command()
def list():
    """登録されているユーザーの一覧を表示します。

    Returns:
        None: 画面に定義済みのユーザー名を表示するのみです。

    """
    typer.echo("登録ユーザー: Alice, Bob, Charlie")


if __name__ == "__main__":
    app()