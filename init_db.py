import sqlite3

conn =  sqlite3.connect("chat_history.db")

conn.executescript("""
CREATE TABLE IF NOT EXISTS users(
    "id" TEXT PRIMARY KEY,
    "identifier" TEXT NOT NULL UNIQUE,
    "metadata" TEXT NOT NULL,
    "createdAt" TEXT
);

CREATE TABLE IF NOT EXISTS threads(
    "id" TEXT PRIMARY KEY,
    "createdAt" TEXT,
    "name" TEXT,
    "userID" TEXT,
    "userIdentifier" TEXT,
    "metadata" TEXT NOT NULL,
    "tags" TEXT
);

CREATE TABLE IF NOT EXISTS steps(
    "id" TEXT PRIMARY KEY,
    "name" TEXT,
    "type" TEXT NOT NULL,
    "threadId" TEXT NOT NULL,
    "parentId" TEXT ,
    "streaming" BOOLEAN,
    "waitForAnswer" BOOLEAN,
    "isError" BOOLEAN,
    "metadata" TEXT,
    "tags" TEXT,
    "input" TEXT,
    "output" TEXT,
    "createdAt"TEXT,
    "command"TEXT,
    "start"TEXT,
    "end"TEXT,
    "generation" TEXT,
    "showInput" TEXT,
    "language" TEXT,
    "indent" INTEGER,
    "defaultOpen" BOOLEAN,
    "autoCollapse" BOOLEAN
    );

CREATE TABLE IF NOT EXISTS elements(
    "id" TEXT PRIMARY KEY,
    "threadID" TEXT,
    "type" TEXT,
    "url" TEXT,
    "chainlitKey" TEXT,
    "name" TEXT NOT NULL,
    "display" TEXT,
    "objectKey" TEXT,
    "size" TEXT,
    "page" INTEGER,
    "language" TEXT,
    "forId" TEXT,
    "mime" TEXT,
    "props" TEXT,
    "autoPlay" BOOLEAN,
    "playerConfig" TEXT);


CREATE TABLE IF NOT EXISTS feedbacks(
    "id" TEXT PRIMARY KEY,
    "forId" TEXT NOT NULL,
    "threadId" TEXT NOT NULL,
    "value" INTEGER NOT NULL,
    "comment" TEXT
);

""")

conn.commit()
conn.close()
print("tables created in chat_history.db")


