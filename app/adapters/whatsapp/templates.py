"""
Predefined WhatsApp Broadcast Templates Configuration.
"""

from typing import Any, Dict

TEMPLATES: Dict[str, Dict[str, Any]] = {
        "tagihan_pembayaran": {
        "name": "tagihan_pembayaran",
        "description": "tagihan_pembayaran (tagihan pembayaran jatuh tempo tgl 1)",
        "language_code": "id",
        "phone_column": "Tlp",
        "header_columns": [],
        "body_columns": [
            "ID Pelanggan",
            "Nama Pelanggan",
            "Alamat",
            "Nama Langganan",
            "Tanggal Jatuh Tempo",
            "Nominal Pembayaran",
            "__NO_VALUE__",
            "Nominal Pembayaran",
            "Link Tripay",
        ],
        "currency_columns": [
            "Nominal Pembayaran",
        ],
        "buttons": [
            {
                "index": 0,
                "sub_type": "url",
                "column": "Link Tripay",
            }
        ],
    },
        "ingatkan_pembayaran":{
        "name": "ingatkan_pembayaran",
        "description": "ingatkan_pembayaran (ingatkan pembayaran sebelum tanggal 15)",
        "language_code": "id",
        "phone_column": "Tlp",
        "header_columns": [],
        "body_columns": [
            "ID Pelanggan",
            "Nama Pelanggan",
            "Alamat",
            "Nama Langganan",
            "Tanggal Jatuh Tempo",
            "Nominal Pembayaran",
            "__NO_VALUE__",
            "Nominal Pembayaran",
            "Link Tripay",
        ],
        "currency_columns": [
            "Nominal Pembayaran",
        ],
        "buttons": [
            {
                "index": 0,
                "sub_type": "url",
                "column": "Link Tripay",
            }
        ],
    },
    "isolir_info": {
        "name": "isolir_info",
        "description": "isolir_info (Notifikasi Isolir)",
        "language_code": "id",
        "phone_column": "Tlp",
        "header_columns": [],
        "body_columns": [
            "ID Pelanggan",
            "Nama Pelanggan",
            "Alamat",
            "Nama Langganan",
            "Tanggal Jatuh Tempo",
            "Nominal Pembayaran",
            "__NO_VALUE__",
            "Nominal Pembayaran",
            "Link Tripay",
        ],
        "currency_columns": [
            "Nominal Pembayaran",
        ],
        "buttons": [
            {
                "index": 0,
                "sub_type": "url",
                "column": "Link Tripay",
            }
        ],
    },
    "kwitansi_pembayaran": {
        "name": "kwitansi_pembayaran",
        "description": "kwitansi_pembayaran (Payment Receipt Notification)",
        "language_code": "id",
        "phone_column": "Tlp",
        "header_columns": [],
        "body_columns": [
            "Nama Pelanggan",
            "Alamat",
            "Nominal Pembayaran",
            "Nama Langganan",
            "__NO_VALUE__",
            "Bulan",
            "Bukti",
        ],
        "currency_columns": [
            "Nominal Pembayaran",
        ],
        "buttons": [],
    },
    "info_gangguan": {
            "name": "info_gangguan",
            "description": "info_gangguan (Notifikasi gangguan ke pelanggan)",
            "language_code": "id",
            "phone_column": "Tlp",
            "header_columns": [],
            "body_columns": [
                "Tanggal",
                "Pukul",
                "Wilayah",
            ],
            "currency_columns": [
                "Nominal Pembayaran",
            ],
            "buttons": [],
        },
        "2026_natal":{
                "name": "2026_natal",
                "description": "2026_natal (Ucapan Natal 2026 & Tahun Baru 2027)",
                "language_code": "id",
                "phone_column": "Tlp",
                "header_columns": [],
                "body_columns": [],
                "currency_columns": [],
                "buttons": [],
            },
}


def get_all_templates() -> Dict[str, Dict[str, Any]]:
    """Return all available predefined templates."""
    return TEMPLATES


def get_template(name: str) -> Dict[str, Any]:
    """Retrieve template configuration by name."""
    return TEMPLATES.get(name, {})
