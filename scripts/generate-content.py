#!/usr/bin/env python3
"""Project explicitly allowed public profile fields into the site's typed data file."""
import argparse
import copy
import json
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CAREER_UPDATES = ROOT / "app/content/approved-career-updates.json"


def bilingual(en, ja):
    return {"en": en, "ja": ja}


PROJECTS = {
    "local-speech": {
        "area": "ai-tools", "order": 1, "home": 1,
        "summary": bilingual("A personal speech tool streams AI-agent responses with synchronized captions.", "AIエージェントの応答を音声で再生し、字幕を同期する個人用ツールです。"),
        "stage": bilingual("Documented personal installations", "個人環境への導入を確認"),
        "problem": bilingual("Listening to an agent response needs coordinated speech, captions and playback controls. A new response also needs a clear way to take over playback.", "エージェントの応答を聞くには、音声・字幕・再生操作を連携させる必要があります。次の応答へ再生を引き継ぐ操作も必要です。"),
        "workflow": bilingual(["Agent response", "Python speech stream", "macOS audio + captions"], ["エージェントの応答", "Pythonで音声を生成", "macOSで音声・字幕を再生"]),
        "decisions": bilingual([
            "The Python service handles streaming synthesis, while the Swift player handles playback and word-timed captions. This gives speech generation and the listening interface separate responsibilities.",
            "Cancellation and playback handover are explicit parts of the player. Existing Herdr and MLX/Kokoro components supply the underlying speech capabilities; the project integrates them into a personal workflow with AI assistance.",
        ], [
            "Pythonのサービスが音声を生成し、Swiftのプレーヤーが再生と単語ごとの字幕表示を担当します。音声生成と操作画面の役割を分けた構成です。",
            "プレーヤーにキャンセルと再生の引き継ぎを実装しました。音声の基盤には既存のHerdrとMLX／Kokoroを利用し、AI支援で個人の作業環境へ組み込んでいます。",
        ]),
        "results": bilingual("I can hear an agent response with captions that stay in time, stop playback when I need to, and let the next response take over.", "エージェントの応答を、字幕を合わせながら聞けます。必要なときは再生を止め、次の応答へ切り替えられます。"),
        "related": ["subsidy-search-pilot", "agent-coordination"],
    },
    "subsidy-search-pilot": {
        "area": "ai-tools", "order": 2, "home": 4,
        "summary": bilingual("A local prototype turns funding needs into search conditions and source-linked subsidy candidates.", "資金ニーズから検索条件を整理し、出典付きの補助金候補を返すローカルプロトタイプです。"),
        "stage": bilingual("Local prototype", "ローカルプロトタイプ"),
        "problem": bilingual("A funding conversation needs to become concrete search conditions, then a set of candidates a reader can check against source material.", "資金調達の相談を具体的な検索条件に変え、元の情報と照合できる候補を提示する必要があります。"),
        "workflow": bilingual(["Funding needs", "Validated conditions + queued search", "Source-linked candidates"], ["資金ニーズ", "条件検証・検索キュー", "出典付きの候補"]),
        "decisions": bilingual([
            "The TypeScript/React workspace connects the conversation layer to a queued Playwright worker. Search execution has its own processing path, separate from the conversation interface.",
            "Server checks validate search conditions, candidate IDs and source excerpts. These checks give the conversation and search components an explicit data boundary.",
        ], [
            "TypeScript／Reactの画面から対話処理とPlaywrightの検索ワーカーを接続しています。検索の実行はキューを通り、対話画面とは別の処理経路を持ちます。",
            "サーバー側で検索条件、候補ID、出典の抜粋を検証します。対話と検索の間で受け渡すデータに、明確な検証の境界を設けています。",
        ]),
        "results": bilingual("A funding conversation can turn into search conditions and candidates a reader can check against the source. It runs locally for now, and the server checks the data in between.", "資金の相談から、検索条件と、元の資料と照合できる候補までつなげられます。いまは手元で動く試作です。受け渡すデータはサーバー側で検証しています。"),
        "related": ["agent-coordination", "local-speech"],
    },
    "agent-coordination": {
        "area": "ai-tools", "order": 3,
        "summary": bilingual("A local service retains agent tasks, decisions and handovers across coordinator changes.", "担当が変わっても、エージェントのタスク・判断・引き継ぎを保持するローカルサービスです。"),
        "stage": bilingual("Local qualification", "ローカル環境での検証段階"),
        "problem": bilingual("Task state needs to survive coordinator changes and restarts, including dispatches whose outcome is uncertain.", "担当の変更や再起動をまたいでタスクの状態を保持し、実行結果が不明な処理を扱う必要があります。"),
        "workflow": bilingual(["Task / handover", "Transactional state + receipts", "Restart reconciliation"], ["タスク・引き継ぎ", "状態の保存・要求の記録", "再起動後の状態確認"]),
        "decisions": bilingual(["Transactional writes, request receipts and version checks protect stored task state. Dispatches with uncertain outcomes wait for reconciliation after restart."], ["トランザクション、要求の記録、バージョン検証で状態を管理します。再起動時に結果が不明な処理は、状態を確認するまで保留します。"]),
        "results": bilingual("Tasks and handovers are still there after a coordinator change or a restart. Work whose result is unclear can be recovered after the restart.", "担当が変わったあとや、再起動のあとでも、タスクと引き継ぎは残っています。結果が不明な処理は、再起動後に復旧できます。"),
        "related": ["subsidy-search-pilot", "markdown-sharing"],
    },
    "markdown-sharing": {
        "area": "ai-tools", "order": 4,
        "summary": bilingual("A Markdown application shares rendered documents through expiring links.", "Markdown文書を、有効期限付きの閲覧リンクで共有するアプリです。"),
        "stage": bilingual("Source implementation reviewed", "ソース実装を確認"),
        "problem": bilingual("Sharing a rendered document needs storage, publication metadata and an expiry boundary.", "文書の共有には、本文の保存、公開情報の管理、有効期限の制御が必要です。"),
        "workflow": bilingual(["Markdown", "R2 document + D1 metadata", "Expiring share link"], ["Markdown文書", "R2に本文・D1に公開情報", "有効期限付きリンク"]),
        "decisions": bilingual(["R2 stores documents and D1 stores publication metadata. Size limits, rate limits, duplicate detection and expiry checks govern the sharing boundary."], ["R2に文書、D1に公開メタデータを保存します。サイズ・リクエスト数の制限、重複検出、有効期限の検証で共有を制御します。"]),
        "results": bilingual("A rendered Markdown document can be shared with a link that expires, and requests to publish one stay within set limits.", "表示したMarkdown文書を、期限のあるリンクで共有できます。公開リクエストには上限があります。"),
        "related": ["agent-coordination", "falconex-site"],
    },
    "event-platform": {
        "area": "data-systems", "order": 1, "home": 2,
        "summary": bilingual("A modular event platform handles LINE-connected reservations and check-in at lower infrastructure cost.", "LINE連携の予約とチェックインを、再利用しやすい構成で処理するイベント基盤です。"),
        "stage": bilingual("Professional work at Generosity", "Generosityでの業務開発"),
        "problem": bilingual("Event configurations needed reusable reservation and check-in features, alongside a reduction in infrastructure cost.", "イベントごとに再利用できる予約・チェックイン機能と、インフラ費の削減が必要でした。"),
        "workflow": bilingual(["LINE reservation", "Lambda + shared validation", "DynamoDB + analytics"], ["LINEから予約", "Lambda・共通検証", "DynamoDB・分析連携"]),
        "decisions": bilingual([
            "Reservation and check-in became modular features. Reusable event configuration and shared validation give repeated event work a common structure.",
            "The rearchitecture uses AWS Lambda and DynamoDB, with Nuxt and TypeScript for the application. An analytics pipeline connects operational data to analysis.",
        ], [
            "予約とチェックインを機能ごとに分離しました。イベント設定とバリデーションを共通化し、繰り返し使う業務に共通の構成を与えています。",
            "AWS LambdaとDynamoDBを使う構成へ再設計し、アプリにはNuxtとTypeScriptを利用しました。分析用のデータ連携も整備しています。",
        ]),
        "results": bilingual("I brought the annual infrastructure cost down, and reservation and check-in can be reused across events.", "年間のインフラ費を下げ、予約とチェックインをイベントをまたいで再利用できるようにしました。"),
        "related": ["event-ticketing", "salon-data-platform"],
    },
    "salon-data-platform": {
        "area": "data-systems", "order": 2, "home": 3,
        "summary": bilingual("A data pipeline connects salon POS exports to validated reports and a dashboard.", "美容室のPOS帳票を取り込み、検証付きの集計とダッシュボードにつなぐ仕組みです。"),
        "stage": bilingual("Client development through FalconeX Inc.", "FalconeX Inc.でのクライアント向け開発"),
        "problem": bilingual("A salon chain needed to connect POS exports to analytical reporting, including complete and date-window imports and checks for missing or duplicate inputs.", "美容室チェーンのPOSデータを分析につなぐため、全件・期間指定の取り込みと、入力の欠落・重複の検証が必要でした。"),
        "workflow": bilingual(["Windows POS export", "Parquet staging → BigQuery", "Validated report + dashboard"], ["Windows POSから帳票出力", "Parquet → BigQuery", "検証付き集計・画面表示"]),
        "decisions": bilingual([
            "Extraction, loading and orchestration have separate responsibilities. Full and date-window imports share a workflow with Parquet staging and BigQuery loading.",
            "Reporting calculations check for missing or duplicate inputs. Scheduled Windows exports include failure handling, while the React/Fastify application presents the reporting workflow.",
        ], [
            "抽出・取り込み・実行管理の役割を分けています。全件と期間指定の取り込みは、Parquet形式での受け渡しとBigQueryへの読み込みを使います。",
            "集計処理で入力の欠落・重複を検証します。Windows上の定期出力には失敗時の処理を組み込み、React／Fastifyでレポートを表示するアプリを開発しました。",
        ]),
        "results": bilingual("People reading the reports can import a complete POS export or a chosen date window. Missing or duplicate inputs are checked, and a scheduled Windows export continues after a failure.", "レポートを見る人は、POS帳票を全件でも、期間を指定しても取り込めます。入力の欠落や重複は検証され、Windowsの定期出力は失敗したあとも続きます。"),
        "related": ["event-platform", "event-ticketing"],
    },
    "event-ticketing": {
        "area": "data-systems", "order": 3,
        "summary": bilingual("A queued ticketing system separates incoming requests from issuance and LINE notifications.", "発券要求の受付と処理を分け、LINE通知につなぐチケットシステムです。"),
        "stage": bilingual("Professional work at Generosity", "Generosityでの業務開発"),
        "problem": bilingual("Ticket-release time creates competing issuance requests that need coordinated processing and stored ticket state.", "チケット公開時に集中する発券要求を処理し、チケットの状態を保存する必要がありました。"),
        "workflow": bilingual(["Ticket request", "BullMQ / Redis worker", "MySQL state + LINE notification"], ["発券要求", "BullMQ・Redisのワーカー", "MySQLへ保存・LINE通知"]),
        "decisions": bilingual(["Producer and worker paths separate request acceptance from ticket issuance. BullMQ/Redis queues connect them, and Prisma/MySQL retain ticket state."], ["要求を受け付ける処理と発券ワーカーを分離しました。BullMQ／Redisのキューで接続し、Prisma／MySQLでチケットの状態を保存します。"]),
        "results": bilingual("When many people request tickets at once, issuance is queued so the requests don't collide. Each ticket's state is saved, and the result goes out on LINE.", "チケットの申し込みが一度に集中しても、発券は順番に処理されてぶつかりません。チケットの状態は保存され、結果はLINEで届きます。"),
        "related": ["event-platform", "agent-coordination"],
    },
    "snap-photobooth": {
        "area": "products-websites", "order": 1,
        "summary": bilingual("Connected photobooth applications let venue staff manage events and guests view photos.", "式場スタッフのイベント管理と、ゲストの写真閲覧をつなぐフォトブース用アプリです。"),
        "stage": bilingual("Product development at Introduction", "Introductionでのプロダクト開発"),
        "problem": bilingual("Venue staff and wedding guests need different interfaces connected to the same photobooth event and captured photos.", "式場スタッフと結婚式のゲストが、同じイベントと撮影写真をそれぞれの画面で扱う必要がありました。"),
        "workflow": bilingual(["Staff event settings", "Firebase + Salsa API", "Guest album + venue display"], ["スタッフのイベント設定", "Firebase・Salsa API", "ゲストのアルバム・会場表示"]),
        "decisions": bilingual(["Event settings, guest albums and venue displays form connected applications. Next.js and Firebase connect these interfaces with the Salsa API."], ["イベント設定、ゲスト向けアルバム、会場表示を連携するアプリとして実装しました。Next.jsとFirebaseを使い、Salsa APIと接続しています。"]),
        "results": bilingual("Venue staff can run the event, guests can look through their photos, and those photos can also be shown in the venue.", "式場のスタッフはイベントを進められ、ゲストは自分たちの写真を見られます。同じ写真を会場でも表示できます。"),
        "related": ["ongy-viewer", "architecture-portfolio"],
    },
    "architecture-portfolio": {
        "area": "products-websites", "order": 2,
        "summary": bilingual("An architecture website pairs project presentation with custom editorial blocks.", "建築事例の紹介と、専用ブロックによる継続的な更新を両立するサイトです。"),
        "stage": bilingual("Website theme development", "Webサイトのテーマ開発"),
        "problem": bilingual("An architecture portfolio needs expressive project pages that editors can keep up to date, including open-house listings and inquiries.", "建築事例を伝えるページを継続して更新し、見学会の案内と問い合わせにつなぐ必要がありました。"),
        "workflow": bilingual(["Editorial blocks", "WordPress / Sage theme", "Projects + inquiries"], ["編集用ブロック", "WordPress・Sageテーマ", "事例紹介・問い合わせ"]),
        "decisions": bilingual(["Custom PHP/Blade blocks support the editorial workflow. The open-house listing falls back to recent events, and a pausable hero respects reduced-motion settings."], ["PHP／Bladeのカスタムブロックで編集を支えます。見学会の予定がない場合は直近の事例を表示し、ヒーロー表示は一時停止と動きを減らす設定に対応します。"]),
        "results": bilingual("Editors can keep project pages current. When no open house is scheduled, recent projects show instead, and the inquiry form moves focus to the field that needs a correction.", "編集する人は、事例ページを自分で更新できます。見学会の予定がなければ直近の事例が表示され、問い合わせでは修正が必要な項目にフォーカスが移ります。"),
        "related": ["falconex-site", "snap-photobooth"],
    },
    "falconex-site": {
        "area": "products-websites", "order": 3,
        "summary": bilingual("A corporate website turns Markdown content into validated company pages and inquiry forms.", "Markdownの内容から会社ページを生成し、ページ情報と問い合わせ入力を検証するサイトです。"),
        "stage": bilingual("Website development at FalconeX Inc.", "FalconeX Inc.でのWebサイト開発"),
        "problem": bilingual("Company pages and inquiry interactions need a maintainable shared content structure and clear validation.", "会社情報と問い合わせを共通の構成で管理し、入力やページ情報を検証する必要がありました。"),
        "workflow": bilingual(["Markdown content", "Metadata validation + PHP theme", "Company pages + inquiries"], ["Markdownの内容", "メタデータ検証・PHPテーマ", "会社ページ・問い合わせ"]),
        "decisions": bilingual(["The theme validates invalid or duplicate metadata before page generation. JavaScript form errors move focus to inquiry fields that need correction."], ["ページ生成時に不正・重複するメタデータを検出します。問い合わせフォームはJavaScriptでエラーを表示し、修正が必要な項目へフォーカスを移します。"]),
        "results": bilingual("Company pages stay consistent because invalid or duplicate metadata is caught before publication. The inquiry form moves focus to the field that needs a correction.", "会社ページは、公開前に不正なデータや重複を見つけるので、内容がずれにくくなります。問い合わせフォームは、修正が必要な項目へフォーカスを移します。"),
        "related": ["architecture-portfolio", "markdown-sharing"],
    },
    "ongy-viewer": {
        "area": "products-websites", "order": 4,
        "summary": bilingual("A research prototype lets businesses browse and organize Instagram stories.", "企業の調査業務でInstagramストーリーを閲覧・整理するプロトタイプです。"),
        "stage": bilingual("Research prototype at Introduction", "Introductionでの調査用プロトタイプ"),
        "problem": bilingual("Business research needed an interface for browsing and organizing Instagram stories.", "企業の調査業務で、Instagramストーリーを閲覧・整理する画面が必要でした。"),
        "workflow": bilingual(["Research task", "Story browsing + organization", "AWS deployment"], ["調査の目的", "ストーリーの閲覧・整理", "AWSへデプロイ"]),
        "decisions": bilingual(["I took the work from interface design through the frontend, backend and the AWS deployment. The technology named in public for this prototype is AWS."], ["画面のデザインから、フロントエンド、バックエンド、AWSへのデプロイまで担当しました。公開している技術はAWSです。"]),
        "results": bilingual("People researching a business can browse Instagram stories and organize them in one place.", "企業の調査をする人は、Instagramのストーリーを閲覧しながら、同じ画面で整理できます。"),
        "related": ["snap-photobooth", "architecture-portfolio"],
    },
}

RESPONSIBILITIES = {
    "TypeScript": ("Application logic and contracts", "アプリの処理・データの型"),
    "Python": ("Speech or data automation", "音声処理・データ処理の自動化"),
    "Swift": ("Native player implementation", "ネイティブプレーヤーの実装"),
    "SwiftUI": ("Player interface", "プレーヤーの画面"),
    "AppKit": ("macOS integration", "macOSとの連携"),
    "AVFoundation": ("Audio playback", "音声の再生"),
    "MLX": ("Local model execution", "ローカルモデルの実行"),
    "Kokoro": ("Speech model", "音声モデル"),
    "React": ("Application interface", "アプリの画面"),
    "Nuxt.js": ("Reservation interface", "予約画面"),
    "AWS Lambda": ("Serverless application processing", "サーバーレスの処理"),
    "DynamoDB": ("Event data storage", "イベントデータの保存"),
    "Zod": ("Shared input validation", "共通の入力検証"),
    "CloudFront": ("Content delivery", "コンテンツ配信"),
    "Fastify": ("Reporting API", "レポート用API"),
    "BigQuery": ("Analytical data and calculations", "分析データの保存・集計"),
    "Google Cloud Storage": ("Ingestion staging storage", "取り込み用の一時保存"),
    "Parquet": ("Staged data exchange", "データの受け渡し形式"),
    "Node.js": ("Application runtime", "アプリの実行環境"),
    "Playwright": ("Queued browser search", "検索キューのブラウザー操作"),
    "Go": ("Coordination service and CLI", "状態管理サービス・CLI"),
    "SQLite": ("Transactional task storage", "タスクの保存・トランザクション"),
    "HTTP/JSON": ("Service API", "サービスのAPI"),
    "Unix sockets": ("Local communication", "ローカルの通信"),
    "Vue.js": ("Ticketing interface", "チケットの画面"),
    "NestJS": ("Ticketing backend", "発券のバックエンド"),
    "BullMQ": ("Issuance queue", "発券キュー"),
    "Redis": ("Queue storage", "キューの保存"),
    "Prisma": ("Ticket persistence access", "チケット保存のデータアクセス"),
    "MySQL": ("Ticket state storage", "チケット状態の保存"),
    "Next.js": ("Connected web applications", "連携するWebアプリ"),
    "Firebase": ("Application data services", "アプリのデータ管理"),
    "Mantine": ("Interface components", "画面の部品"),
    "Salsa API": ("Photobooth integration", "フォトブースとの連携"),
    "WordPress": ("Content management", "コンテンツ管理"),
    "Sage": ("Theme structure", "テーマの構成"),
    "PHP": ("Theme and page processing", "テーマ・ページの処理"),
    "Blade": ("Editorial templates", "編集用テンプレート"),
    "JavaScript": ("Browser interactions and validation", "画面の操作・入力検証"),
    "Tailwind CSS": ("Interface styling", "画面のスタイル"),
    "Vite": ("Frontend asset build", "フロントエンドのビルド"),
    "Markdown": ("Page content", "ページの内容"),
    "Cloudflare Workers": ("Sharing application runtime", "共有アプリの実行環境"),
    "Hono": ("Sharing request handling", "共有リクエストの処理"),
    "R2": ("Document storage", "文書の保存"),
    "D1": ("Publication metadata", "公開メタデータ"),
    "markdown-it": ("Markdown rendering", "Markdownの表示"),
    "AWS": ("Prototype deployment", "プロトタイプのデプロイ"),
}


def project_projection(source):
    slug = source["slug"]
    editorial = PROJECTS[slug]
    evidence_en = "Supply attributable measurements, current use/release records and any permitted collaborator quote; include period, scope and method."
    evidence_ja = "測定の期間・対象・方法、現在の利用・公開状況、掲載許可のある協力者のコメントを用意してください。"
    if slug == "subsidy-search-pilot":
        evidence_en = "Supply a versioned evaluation set, baseline, model/configuration/date, scoring method, aggregate outcomes, failures, cost and latency."
        evidence_ja = "版を固定した評価セット、ベースライン、モデル・設定・日付、採点方法、集計結果、失敗例、費用、遅延を用意してください。"
    if slug == "event-platform":
        evidence_en = "Document the annual cost baseline/comparison periods, included services and measurement method for the confirmed approximate headline."
        evidence_ja = "確認済みの概算値について、比較する年度、対象サービス、集計方法を用意してください。"
    if slug == "markdown-sharing":
        evidence_en += " Verify that the deployed application matches the reviewed source."
        evidence_ja += " 公開環境と確認したソースの機能が一致するか検証してください。"
    if slug == "ongy-viewer":
        evidence_en += " Supply an authoritative original stack record."
        evidence_ja += " 当時の技術構成が分かる一次資料も用意してください。"

    artifact_en = "Supply approved screenshots or synthetic examples, a recording, public artifact/code links and required credits."
    artifact_ja = "掲載許可のある画面か合成データの例、録画、公開できる成果物・コードのリンク、必要なクレジットを用意してください。"
    if slug == "subsidy-search-pilot":
        artifact_en += " Confirm ownership and publication rights before sharing code or recordings."
        artifact_ja += " コードや録画の掲載前に、所有権と公開権限を確認してください。"

    stack_roles = {"local-speech": {"Python": ("Streaming speech synthesis", "音声のストリーミング生成")}, "salon-data-platform": {"Python": ("Scheduled Windows POS report exports", "Windows POSの定期帳票出力")}}
    project = {
        "id": source["id"], "slug": slug, "legacySlugs": source.get("legacy_slugs", []),
        "title": source["title"], "summary": editorial["summary"], "description": source["description"],
        "association": bilingual(source["association_public_en"], source["association_public"]),
        "contribution": source["role_public"], "area": editorial["area"],
        "collectionOrder": editorial["order"], "homeOrder": editorial.get("home"),
        **{key: editorial[key] for key in ["stage", "problem", "workflow", "decisions", "results", "related"]},
        "stack": [{"name": name, "responsibility": bilingual(*stack_roles.get(slug, {}).get(name, RESPONSIBILITIES[name]))} for name in source["stack"]],
    }
    # Public pages do not include infrastructure cost-reduction figures.
    return project


def project_profile(profile, revision):
    approved_slugs = {project["slug"] for project in json.loads(CAREER_UPDATES.read_text())["projects"]}
    selected = [project for project in profile["selected_projects"] if project["slug"] not in approved_slugs]
    if {project["slug"] for project in selected} != set(PROJECTS):
        raise ValueError("Review the explicit 11-project publication allowlist before regenerating")
    content = {
        "source": {"repository": "kentosity/resume", "revision": revision, "reviewedOn": profile["reviewed_on"]},
        "identity": {
            "name": bilingual(profile["identity"]["name"], profile["identity"]["name_ja"]),
            "location": bilingual(profile["identity"]["location"], "東京、日本"),
            "role": profile["experience"][0]["title"],
            "email": "kento.iizuka@icloud.com", "origin": profile["links"]["portfolio"],
        },
        "links": [{"label": label, "url": profile["links"][key]} for key, label in [("github", "GitHub"), ("linkedin", "LinkedIn"), ("wantedly", "Wantedly"), ("lapras", "LAPRAS")]],
        "introduction": bilingual("I’m an AI Engineer. I build web products, data pipelines and AI-assisted tools that make business workflows easier to run.", "AIエンジニアの飯塚健杜です。Webプロダクト、データ連携、AIを活用した業務ツールを作り、仕事の流れを回しやすくしています。"),
        "about": profile["about"],
        "experience": [{"id": item["id"], "company": item["company"], "title": item["title"], "period": item["display_period"], "summary": item["summary"], "bullets": item["bullets"]} for item in profile["experience"]],
        "skills": [{"title": bilingual(item["group"], item["group_ja"]), "items": bilingual(item["items"], [profile["technical_labels_ja"].get(name, name) for name in item["items"]])} for item in profile["skills"]],
        "education": [{"school": bilingual(item["school"], item["school_ja"]), "description": item["public_description"]} for item in profile["education"]],
        "projects": [project_projection(project) for project in selected],
    }
    return apply_approved_career_updates(content)


def apply_approved_career_updates(content):
    updated = copy.deepcopy(content)
    approved = json.loads(CAREER_UPDATES.read_text())
    updated["source"]["amendments"] = {
        "file": str(CAREER_UPDATES.relative_to(ROOT)),
        "reviewedOn": approved["reviewedOn"],
    }
    updated["identity"]["role"] = approved["identityRole"]
    updated["introduction"] = approved["introduction"]
    updated["about"] = approved["about"]

    approved_link_urls = approved.get("linkUrls", {})
    for link in updated["links"]:
        link["url"] = approved_link_urls.get(link["label"], link["url"])

    experience_by_id = {item["id"]: item for item in updated["experience"]}
    experience_by_id.update({item["id"]: item for item in approved["experience"]})
    experience_order = approved["experienceOrder"]
    remaining_ids = [identifier for identifier in experience_by_id if identifier not in experience_order]
    updated["experience"] = [experience_by_id[identifier] for identifier in [*experience_order, *remaining_ids]]
    for item in updated["experience"]:
        if isinstance(item["company"], str):
            item["company"] = bilingual(item["company"], item["company"])

    projects_by_slug = {project["slug"]: project for project in updated["projects"]}
    for slug, correction in approved["projectCorrections"].items():
        projects_by_slug[slug].update(correction)
    projects_by_slug.update({project["slug"]: project for project in approved["projects"]})
    updated["projects"] = list(projects_by_slug.values())
    return updated


def main():
    parser = argparse.ArgumentParser()
    source = parser.add_mutually_exclusive_group(required=True)
    source.add_argument("--profile", type=Path)
    source.add_argument("--apply-approved-updates", action="store_true")
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    output = ROOT / "app/content/site-content.ts"
    if args.apply_approved_updates:
        current_content = json.loads(output.read_text().split(" = ", 1)[1].removesuffix(";\n"))
        content = apply_approved_career_updates(current_content)
    else:
        profile_path = args.profile.resolve()
        revision = subprocess.check_output(["git", "-C", str(profile_path.parent), "rev-parse", "HEAD"], text=True).strip()
        content = project_profile(json.loads(profile_path.read_text()), revision)
    rendered = 'import type { SiteContent } from "./model";\n\nexport const siteContent: SiteContent = ' + json.dumps(content, ensure_ascii=False, indent=2) + ";\n"
    if args.check:
        if output.read_text() != rendered:
            raise SystemExit("Public content is out of sync")
        print("Public projection matches its source and approved editorial rules")
    else:
        output.write_text(rendered)
        print(f"Generated {len(content['projects'])} public project records and bilingual career content")


if __name__ == "__main__":
    main()
