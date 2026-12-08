"""مولّد تلقائياً — مكتبة nkosi لـ APL.

مكتبة nkosi للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية nkosi، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

NKOSI_FUNCS = {
    "نكوسي_ديسكوفيري_جلب_لوكال_يب": "nkosi.discovery.get_local_ip",
    "نكوسي_ديسكوفيري_جلب_نيتورك_ديفيسيس": "nkosi.discovery.get_network_devices",
    "نكوسي_ديسكوفيري_ديسكوفير_ديفيسيس": "nkosi.discovery.discover_devices",
    "نكوسي_ديسكوفيري_هل_لينوكس": "nkosi.discovery.is_linux",
    "نكوسي_ديسكوفيري_هل_ماكوس": "nkosi.discovery.is_macos",
    "نكوسي_ديسكوفيري_هل_نوافذ": "nkosi.discovery.is_windows",
    "نكوسي_سكانير_بينج": "nkosi.scanner.ping",
    "نكوسي_سكانير_بينج_سويب": "nkosi.scanner.ping_sweep",
    "نكوسي_فيسواليزير_OSI_فيسواليزير": "nkosi.visualizer.OSIVisualizer",
    "نكوسي_فيسواليزير_OSI_فيسواليزير_امسح_سجل": "nkosi.visualizer.OSIVisualizer.clear_log",
    "نكوسي_فيسواليزير_OSI_فيسواليزير_امسح_لير_بيانات": "nkosi.visualizer.OSIVisualizer.clear_layer_data",
    "نكوسي_فيسواليزير_OSI_فيسواليزير_بدء_سيرفيرس": "nkosi.visualizer.OSIVisualizer.start_servers",
    "نكوسي_فيسواليزير_OSI_فيسواليزير_بروسيس_كويوي": "nkosi.visualizer.OSIVisualizer.process_queue",
    "نكوسي_فيسواليزير_OSI_فيسواليزير_بويلد_كونترولس": "nkosi.visualizer.OSIVisualizer.build_controls",
    "نكوسي_فيسواليزير_OSI_فيسواليزير_بويلد_لوجس": "nkosi.visualizer.OSIVisualizer.build_logs",
    "نكوسي_فيسواليزير_OSI_فيسواليزير_بويلد_وسي_ليرس": "nkosi.visualizer.OSIVisualizer.build_osi_layers",
    "نكوسي_فيسواليزير_OSI_فيسواليزير_بويلد_وي": "nkosi.visualizer.OSIVisualizer.build_ui",
    "نكوسي_فيسواليزير_OSI_فيسواليزير_تيست_كونيكتيون": "nkosi.visualizer.OSIVisualizer.test_connection",
    "نكوسي_فيسواليزير_OSI_فيسواليزير_حدّث_لير_بيانات": "nkosi.visualizer.OSIVisualizer.update_layer_data",
    "نكوسي_فيسواليزير_OSI_فيسواليزير_ديسكوفير_نيتورك_ديفيسيس": "nkosi.visualizer.OSIVisualizer.discover_network_devices",
    "نكوسي_فيسواليزير_OSI_فيسواليزير_ساف_سجل": "nkosi.visualizer.OSIVisualizer.save_log",
    "نكوسي_فيسواليزير_OSI_فيسواليزير_سجل": "nkosi.visualizer.OSIVisualizer.log",
    "نكوسي_فيسواليزير_OSI_فيسواليزير_سيمولات_وسي_فلو": "nkosi.visualizer.OSIVisualizer.simulate_osi_flow",
    "نكوسي_فيسواليزير_OSI_فيسواليزير_سيند_تكب_ميساج": "nkosi.visualizer.OSIVisualizer.send_tcp_message",
    "نكوسي_فيسواليزير_OSI_فيسواليزير_سيند_ملف": "nkosi.visualizer.OSIVisualizer.send_file",
    "نكوسي_فيسواليزير_OSI_فيسواليزير_سيند_ملف_ديالوج": "nkosi.visualizer.OSIVisualizer.send_file_dialog",
    "نكوسي_فيسواليزير_OSI_فيسواليزير_سيند_ميساج": "nkosi.visualizer.OSIVisualizer.send_message",
    "نكوسي_فيسواليزير_OSI_فيسواليزير_سيند_ودب_ميساج": "nkosi.visualizer.OSIVisualizer.send_udp_message",
    "نكوسي_فيسواليزير_OSI_فيسواليزير_عند_بروتوكول_تشانج": "nkosi.visualizer.OSIVisualizer.on_protocol_change",
    "نكوسي_فيسواليزير_OSI_فيسواليزير_عند_ديفيك_سيليكت": "nkosi.visualizer.OSIVisualizer.on_device_select",
    "نكوسي_فيسواليزير_OSI_فيسواليزير_هاندل_ملف_ترانسفير_حدّث": "nkosi.visualizer.OSIVisualizer.handle_file_transfer_update",
    "نكوسي_فيسواليزير_OSI_فيسواليزير_هاندل_ينكومينج_تكب": "nkosi.visualizer.OSIVisualizer.handle_incoming_tcp",
    "نكوسي_فيسواليزير_OSI_فيسواليزير_هاندل_ينكومينج_ودب": "nkosi.visualizer.OSIVisualizer.handle_incoming_udp",
    "نكوسي_فيسواليزير_OSI_فيسواليزير_هيغليغت_لير": "nkosi.visualizer.OSIVisualizer.highlight_layer",
    "نكوسي_فيسواليزير_مين": "nkosi.visualizer.main",
    "نكوسي_كلي_بارس_ارجس": "nkosi.cli.parse_args",
    "نكوسي_كلي_بدء_فيسواليزير": "nkosi.cli.start_visualizer",
    "نكوسي_كلي_ديسكوفير_ديفيسيس": "nkosi.cli.discover_devices",
    "نكوسي_كلي_مين": "nkosi.cli.main",
    "نكوسي_كومونيكاتيون_TCP_سيرفير": "nkosi.communication.TCPServer",
    "نكوسي_كومونيكاتيون_TCP_سيرفير_إيقاف": "nkosi.communication.TCPServer.stop",
    "نكوسي_كومونيكاتيون_TCP_سيرفير_بدء": "nkosi.communication.TCPServer.start",
    "نكوسي_كومونيكاتيون_TCP_سيرفير_برودكاست": "nkosi.communication.TCPServer.broadcast",
    "نكوسي_كومونيكاتيون_TCP_سيرفير_سيند_إلى_كلينت": "nkosi.communication.TCPServer.send_to_client",
    "نكوسي_كومونيكاتيون_TCP_كلينت": "nkosi.communication.TCPClient",
    "نكوسي_كومونيكاتيون_TCP_كلينت_تيست_كونيكتيون": "nkosi.communication.TCPClient.test_connection",
    "نكوسي_كومونيكاتيون_TCP_كلينت_ديسكونيكت": "nkosi.communication.TCPClient.disconnect",
    "نكوسي_كومونيكاتيون_TCP_كلينت_سيند": "nkosi.communication.TCPClient.send",
    "نكوسي_كومونيكاتيون_TCP_كلينت_كونيكت": "nkosi.communication.TCPClient.connect",
    "نكوسي_كومونيكاتيون_UDP_سيرفير": "nkosi.communication.UDPServer",
    "نكوسي_كومونيكاتيون_UDP_سيرفير_إيقاف": "nkosi.communication.UDPServer.stop",
    "نكوسي_كومونيكاتيون_UDP_سيرفير_بدء": "nkosi.communication.UDPServer.start",
    "نكوسي_كومونيكاتيون_UDP_سيرفير_برودكاست": "nkosi.communication.UDPServer.broadcast",
    "نكوسي_كومونيكاتيون_UDP_سيرفير_سيند": "nkosi.communication.UDPServer.send",
    "نكوسي_كومونيكاتيون_UDP_كلينت": "nkosi.communication.UDPClient",
    "نكوسي_كومونيكاتيون_UDP_كلينت_إيقاف": "nkosi.communication.UDPClient.stop",
    "نكوسي_كومونيكاتيون_UDP_كلينت_بدء": "nkosi.communication.UDPClient.start",
    "نكوسي_كومونيكاتيون_UDP_كلينت_برودكاست": "nkosi.communication.UDPClient.broadcast",
    "نكوسي_كومونيكاتيون_UDP_كلينت_سيند": "nkosi.communication.UDPClient.send",
    "نكوسي_كومونيكاتيون_ترانسفير_ستاتوس": "nkosi.communication.TransferStatus",
    "نكوسي_كومونيكاتيون_ملف_ترانسفير": "nkosi.communication.FileTransfer",
    "نكوسي_كومونيكاتيون_ملف_ترانسفير_إلى_قاموس": "nkosi.communication.FileTransfer.to_dict",
    "نكوسي_كومونيكاتيون_ملف_ترانسفير_بدء": "nkosi.communication.FileTransfer.start",
    "نكوسي_كومونيكاتيون_ملف_ترانسفير_حدّث_بروجريس": "nkosi.communication.FileTransfer.update_progress",
    "نكوسي_كومونيكاتيون_ملف_ترانسفير_فيل": "nkosi.communication.FileTransfer.fail",
    "نكوسي_كومونيكاتيون_ملف_ترانسفير_كومبليت": "nkosi.communication.FileTransfer.complete",
}

NKOSI_CONSTS = {
    "نكوسي_كومونيكاتيون_MAX_FILE_SIZE": "nkosi.communication.MAX_FILE_SIZE",
    "نكوسي_كومونيكاتيون_بوفير_SIZE": "nkosi.communication.BUFFER_SIZE",
    "نكوسي_كومونيكاتيون_ترانسفير_ستاتوس_IN_بروجريس": "nkosi.communication.TransferStatus.IN_PROGRESS",
    "نكوسي_كومونيكاتيون_ترانسفير_ستاتوس_بيندينج": "nkosi.communication.TransferStatus.PENDING",
    "نكوسي_كومونيكاتيون_ترانسفير_ستاتوس_فيليد": "nkosi.communication.TransferStatus.FAILED",
    "نكوسي_كومونيكاتيون_ترانسفير_ستاتوس_كومبليتيد": "nkosi.communication.TransferStatus.COMPLETED",
    "نكوسي_كومونيكاتيون_مهلة": "nkosi.communication.TIMEOUT",
}

IMPORT_MODULES = ['nkosi', 'nkosi.cli', 'nkosi.communication', 'nkosi.discovery', 'nkosi.scanner', 'nkosi.visualizer']
IMPORT_CHECK = r"(?<![\w.])(?:nkosi)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

NKOSI_HELP = [
    "# nkosi - مكتبة nkosi للغة APL",
]

_NKOSI_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _nkosi_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in NKOSI_CONSTS:
        return NKOSI_CONSTS[word]
    if word in NKOSI_FUNCS:
        return NKOSI_FUNCS[word] + (open_paren or "")
    return match.group(0)


def NKOSI_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _NKOSI_TOKEN.sub(_nkosi_replace, text)
