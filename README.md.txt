# 学生データETLプロジェクト

## 概要
CSV形式の学生データを読み込み、条件で加工し、
CSVおよびSQLiteデータベースに保存するETL処理です。

## 使用技術
- Python
- pandas
- sqlite3

## 処理内容（ETL）
1. CSVファイルを読み込み（Extract）
2. スコアが70以上のデータを抽出（Transform）
3. 評価ランク（A/B/C）を付与（Transform）
4. 加工後データをCSVに保存（Load）
5. SQLiteデータベースに保存（Load）

## 工夫した点
- 設定値を config.py に分離
- ログファイルに処理状況を出力
- try / except によるエラー対策
- タスクスケジューラでの自動実行

## 実行方法
```bash
python etl_students.py