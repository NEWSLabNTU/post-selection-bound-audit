-- CL1294 draft. Provisioning and authority belong to the independent site custodian.
-- One database across run roots. No replace, reset, grant, rollback of consumed slots or TTL.
CREATE TABLE evaluation(
  quota TEXT PRIMARY KEY NOT NULL, identity TEXT UNIQUE NOT NULL, run TEXT UNIQUE NOT NULL,
  binding TEXT UNIQUE NOT NULL, plan TEXT NOT NULL, start_line TEXT UNIQUE NOT NULL,
  mkdir_ticket TEXT UNIQUE NOT NULL, file_ticket TEXT UNIQUE NOT NULL,
  state TEXT NOT NULL, reader_link TEXT, receipt TEXT
);
CREATE TABLE counted(
  sequence INTEGER PRIMARY KEY AUTOINCREMENT, run TEXT NOT NULL REFERENCES evaluation(run),
  operation TEXT NOT NULL CHECK(operation IN ('mkdir','exclusive')),
  ticket TEXT NOT NULL UNIQUE, UNIQUE(run,operation)
);
CREATE TABLE journal(
  entry INTEGER PRIMARY KEY AUTOINCREMENT, run TEXT NOT NULL REFERENCES evaluation(run),
  tag TEXT NOT NULL, body BLOB NOT NULL, acknowledgment BLOB NOT NULL,
  proof BLOB NOT NULL, UNIQUE(run,tag)
);
