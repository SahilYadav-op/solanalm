"""Tests for treasury key storage (no network, no real keys)."""

import logging
import os
import stat

import pytest
from solders.keypair import Keypair

from core.payments.key_storage import EnvironmentKeyStorage, FileKeyStorage


@pytest.mark.asyncio
async def test_env_storage_never_logs_secret_key(caplog):
    keypair = Keypair()
    storage = EnvironmentKeyStorage(env_var="SOLANALM_TEST_TREASURY_KEY")

    with caplog.at_level(logging.DEBUG):
        await storage.save_keypair(keypair)

    secret_b58 = str(keypair)  # solders renders the 64-byte secret as base58
    assert secret_b58 not in caplog.text
    assert str(keypair.pubkey()) in caplog.text


@pytest.mark.asyncio
async def test_file_storage_round_trip_is_owner_only(tmp_path):
    path = tmp_path / "keys" / "treasury.json"
    keypair = Keypair()
    storage = FileKeyStorage(str(path))

    await storage.save_keypair(keypair)

    if os.name == "posix":
        assert stat.S_IMODE(path.stat().st_mode) == 0o600
    loaded = await storage.load_keypair()
    assert loaded.pubkey() == keypair.pubkey()


@pytest.mark.asyncio
async def test_file_storage_tightens_existing_file_permissions(tmp_path):
    path = tmp_path / "treasury.json"
    path.write_text("[]")
    os.chmod(path, 0o644)

    await FileKeyStorage(str(path)).save_keypair(Keypair())

    if os.name == "posix":
        assert stat.S_IMODE(path.stat().st_mode) == 0o600


@pytest.mark.asyncio
async def test_encrypted_file_round_trip(tmp_path):
    path = tmp_path / "treasury.enc"
    keypair = Keypair()

    await FileKeyStorage(str(path), password="correct horse").save_keypair(keypair)

    assert path.read_text().startswith("encrypted:")
    loaded = await FileKeyStorage(str(path), password="correct horse").load_keypair()
    assert loaded.pubkey() == keypair.pubkey()
