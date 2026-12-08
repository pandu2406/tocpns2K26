-- Skema Database Supabase untuk Riwayat & Analisis Nilai CAT SKD CPNS 2026
-- Jalankan SQL ini di: Supabase Dashboard -> SQL Editor -> New query -> Run

create table if not exists public.tryout_history (
  id text primary key,
  package_id text not null,
  title text not null,
  peserta_nama text not null default 'Peserta',
  peserta_no text not null default '-',
  peserta_instansi text not null default 'Umum',
  run_number integer not null default 1,
  seed bigint not null default 0,
  seed_hex text not null default '00000000',
  sample_seed bigint,
  flip_mode text not null default 'subtest',
  shuffle_options boolean not null default true,
  formasi text not null default 'umum',
  timer_mode text not null default '100',
  started_at timestamptz not null,
  finished_at timestamptz not null,
  duration_used_seconds integer,
  answered_count integer not null default 0,
  empty_count integer not null default 0,
  score_twk integer not null default 0,
  score_tiu integer not null default 0,
  score_tkp integer not null default 0,
  score_total integer not null default 0,
  passed boolean not null default false,
  payload jsonb not null,
  created_at timestamptz not null default now()
);

create index if not exists idx_tryout_history_finished_at
  on public.tryout_history (finished_at desc);

create index if not exists idx_tryout_history_peserta
  on public.tryout_history (peserta_nama);

create index if not exists idx_tryout_history_package
  on public.tryout_history (package_id);

-- Aktifkan Row Level Security (RLS)
-- Catatan: API backend (/api/history/* di server.mjs & Vercel api/router.mjs) memakai
-- SUPABASE_SERVICE_ROLE_KEY yang otomatis melewati RLS secara aman di sisi server,
-- sehingga browser pengguna tidak pernah mengakses database Supabase secara langsung.
alter table public.tryout_history enable row level security;
