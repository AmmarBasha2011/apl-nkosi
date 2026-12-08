# مكتبة nkosi للغة APL

مكتبة nkosi للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `nkosi`.

## التثبيت

```
عمار مكتبة تحميل nkosi
```

أو من داخل مشروعك:

```apl
استورد nkosi
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `nkosi`، فلازم تكون متسطبة:

```
pip install nkosi
```

## الكلمات اللي بتضيفها

**73 عنصراً عربياً** (الدوال: 66، الثوابت: 7).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `نكوسي_ديسكوفيري_جلب_لوكال_يب` | `nkosi.discovery.get_local_ip` | دالة |
| `نكوسي_ديسكوفيري_جلب_نيتورك_ديفيسيس` | `nkosi.discovery.get_network_devices` | دالة |
| `نكوسي_ديسكوفيري_ديسكوفير_ديفيسيس` | `nkosi.discovery.discover_devices` | دالة |
| `نكوسي_ديسكوفيري_هل_لينوكس` | `nkosi.discovery.is_linux` | دالة |
| `نكوسي_ديسكوفيري_هل_ماكوس` | `nkosi.discovery.is_macos` | دالة |
| `نكوسي_ديسكوفيري_هل_نوافذ` | `nkosi.discovery.is_windows` | دالة |
| `نكوسي_سكانير_بينج` | `nkosi.scanner.ping` | دالة |
| `نكوسي_سكانير_بينج_سويب` | `nkosi.scanner.ping_sweep` | دالة |
| `نكوسي_فيسواليزير_OSI_فيسواليزير` | `nkosi.visualizer.OSIVisualizer` | دالة |
| `نكوسي_فيسواليزير_OSI_فيسواليزير_امسح_سجل` | `nkosi.visualizer.OSIVisualizer.clear_log` | دالة |
| `نكوسي_فيسواليزير_OSI_فيسواليزير_امسح_لير_بيانات` | `nkosi.visualizer.OSIVisualizer.clear_layer_data` | دالة |
| `نكوسي_فيسواليزير_OSI_فيسواليزير_بدء_سيرفيرس` | `nkosi.visualizer.OSIVisualizer.start_servers` | دالة |
| `نكوسي_فيسواليزير_OSI_فيسواليزير_بروسيس_كويوي` | `nkosi.visualizer.OSIVisualizer.process_queue` | دالة |
| `نكوسي_فيسواليزير_OSI_فيسواليزير_بويلد_كونترولس` | `nkosi.visualizer.OSIVisualizer.build_controls` | دالة |
| `نكوسي_فيسواليزير_OSI_فيسواليزير_بويلد_لوجس` | `nkosi.visualizer.OSIVisualizer.build_logs` | دالة |
| `نكوسي_فيسواليزير_OSI_فيسواليزير_بويلد_وسي_ليرس` | `nkosi.visualizer.OSIVisualizer.build_osi_layers` | دالة |
| `نكوسي_فيسواليزير_OSI_فيسواليزير_بويلد_وي` | `nkosi.visualizer.OSIVisualizer.build_ui` | دالة |
| `نكوسي_فيسواليزير_OSI_فيسواليزير_تيست_كونيكتيون` | `nkosi.visualizer.OSIVisualizer.test_connection` | دالة |
| `نكوسي_فيسواليزير_OSI_فيسواليزير_حدّث_لير_بيانات` | `nkosi.visualizer.OSIVisualizer.update_layer_data` | دالة |
| `نكوسي_فيسواليزير_OSI_فيسواليزير_ديسكوفير_نيتورك_ديفيسيس` | `nkosi.visualizer.OSIVisualizer.discover_network_devices` | دالة |
| `نكوسي_فيسواليزير_OSI_فيسواليزير_ساف_سجل` | `nkosi.visualizer.OSIVisualizer.save_log` | دالة |
| `نكوسي_فيسواليزير_OSI_فيسواليزير_سجل` | `nkosi.visualizer.OSIVisualizer.log` | دالة |
| `نكوسي_فيسواليزير_OSI_فيسواليزير_سيمولات_وسي_فلو` | `nkosi.visualizer.OSIVisualizer.simulate_osi_flow` | دالة |
| `نكوسي_فيسواليزير_OSI_فيسواليزير_سيند_تكب_ميساج` | `nkosi.visualizer.OSIVisualizer.send_tcp_message` | دالة |
| `نكوسي_فيسواليزير_OSI_فيسواليزير_سيند_ملف` | `nkosi.visualizer.OSIVisualizer.send_file` | دالة |
| `نكوسي_فيسواليزير_OSI_فيسواليزير_سيند_ملف_ديالوج` | `nkosi.visualizer.OSIVisualizer.send_file_dialog` | دالة |
| `نكوسي_فيسواليزير_OSI_فيسواليزير_سيند_ميساج` | `nkosi.visualizer.OSIVisualizer.send_message` | دالة |
| `نكوسي_فيسواليزير_OSI_فيسواليزير_سيند_ودب_ميساج` | `nkosi.visualizer.OSIVisualizer.send_udp_message` | دالة |
| `نكوسي_فيسواليزير_OSI_فيسواليزير_عند_بروتوكول_تشانج` | `nkosi.visualizer.OSIVisualizer.on_protocol_change` | دالة |
| `نكوسي_فيسواليزير_OSI_فيسواليزير_عند_ديفيك_سيليكت` | `nkosi.visualizer.OSIVisualizer.on_device_select` | دالة |
| `نكوسي_فيسواليزير_OSI_فيسواليزير_هاندل_ملف_ترانسفير_حدّث` | `nkosi.visualizer.OSIVisualizer.handle_file_transfer_update` | دالة |
| `نكوسي_فيسواليزير_OSI_فيسواليزير_هاندل_ينكومينج_تكب` | `nkosi.visualizer.OSIVisualizer.handle_incoming_tcp` | دالة |
| `نكوسي_فيسواليزير_OSI_فيسواليزير_هاندل_ينكومينج_ودب` | `nkosi.visualizer.OSIVisualizer.handle_incoming_udp` | دالة |
| `نكوسي_فيسواليزير_OSI_فيسواليزير_هيغليغت_لير` | `nkosi.visualizer.OSIVisualizer.highlight_layer` | دالة |
| `نكوسي_فيسواليزير_مين` | `nkosi.visualizer.main` | دالة |
| `نكوسي_كلي_بارس_ارجس` | `nkosi.cli.parse_args` | دالة |
| `نكوسي_كلي_بدء_فيسواليزير` | `nkosi.cli.start_visualizer` | دالة |
| `نكوسي_كلي_ديسكوفير_ديفيسيس` | `nkosi.cli.discover_devices` | دالة |
| `نكوسي_كلي_مين` | `nkosi.cli.main` | دالة |
| `نكوسي_كومونيكاتيون_TCP_سيرفير` | `nkosi.communication.TCPServer` | دالة |
| `نكوسي_كومونيكاتيون_TCP_سيرفير_إيقاف` | `nkosi.communication.TCPServer.stop` | دالة |
| `نكوسي_كومونيكاتيون_TCP_سيرفير_بدء` | `nkosi.communication.TCPServer.start` | دالة |
| `نكوسي_كومونيكاتيون_TCP_سيرفير_برودكاست` | `nkosi.communication.TCPServer.broadcast` | دالة |
| `نكوسي_كومونيكاتيون_TCP_سيرفير_سيند_إلى_كلينت` | `nkosi.communication.TCPServer.send_to_client` | دالة |
| `نكوسي_كومونيكاتيون_TCP_كلينت` | `nkosi.communication.TCPClient` | دالة |
| `نكوسي_كومونيكاتيون_TCP_كلينت_تيست_كونيكتيون` | `nkosi.communication.TCPClient.test_connection` | دالة |
| `نكوسي_كومونيكاتيون_TCP_كلينت_ديسكونيكت` | `nkosi.communication.TCPClient.disconnect` | دالة |
| `نكوسي_كومونيكاتيون_TCP_كلينت_سيند` | `nkosi.communication.TCPClient.send` | دالة |
| `نكوسي_كومونيكاتيون_TCP_كلينت_كونيكت` | `nkosi.communication.TCPClient.connect` | دالة |
| `نكوسي_كومونيكاتيون_UDP_سيرفير` | `nkosi.communication.UDPServer` | دالة |
| `نكوسي_كومونيكاتيون_UDP_سيرفير_إيقاف` | `nkosi.communication.UDPServer.stop` | دالة |
| `نكوسي_كومونيكاتيون_UDP_سيرفير_بدء` | `nkosi.communication.UDPServer.start` | دالة |
| `نكوسي_كومونيكاتيون_UDP_سيرفير_برودكاست` | `nkosi.communication.UDPServer.broadcast` | دالة |
| `نكوسي_كومونيكاتيون_UDP_سيرفير_سيند` | `nkosi.communication.UDPServer.send` | دالة |
| `نكوسي_كومونيكاتيون_UDP_كلينت` | `nkosi.communication.UDPClient` | دالة |
| `نكوسي_كومونيكاتيون_UDP_كلينت_إيقاف` | `nkosi.communication.UDPClient.stop` | دالة |
| `نكوسي_كومونيكاتيون_UDP_كلينت_بدء` | `nkosi.communication.UDPClient.start` | دالة |
| `نكوسي_كومونيكاتيون_UDP_كلينت_برودكاست` | `nkosi.communication.UDPClient.broadcast` | دالة |
| `نكوسي_كومونيكاتيون_UDP_كلينت_سيند` | `nkosi.communication.UDPClient.send` | دالة |
| `نكوسي_كومونيكاتيون_ترانسفير_ستاتوس` | `nkosi.communication.TransferStatus` | دالة |
| `نكوسي_كومونيكاتيون_ملف_ترانسفير` | `nkosi.communication.FileTransfer` | دالة |
| `نكوسي_كومونيكاتيون_ملف_ترانسفير_إلى_قاموس` | `nkosi.communication.FileTransfer.to_dict` | دالة |
| `نكوسي_كومونيكاتيون_ملف_ترانسفير_بدء` | `nkosi.communication.FileTransfer.start` | دالة |
| `نكوسي_كومونيكاتيون_ملف_ترانسفير_حدّث_بروجريس` | `nkosi.communication.FileTransfer.update_progress` | دالة |
| `نكوسي_كومونيكاتيون_ملف_ترانسفير_فيل` | `nkosi.communication.FileTransfer.fail` | دالة |
| `نكوسي_كومونيكاتيون_ملف_ترانسفير_كومبليت` | `nkosi.communication.FileTransfer.complete` | دالة |
| `نكوسي_كومونيكاتيون_MAX_FILE_SIZE` | `nkosi.communication.MAX_FILE_SIZE` | ثابت |
| `نكوسي_كومونيكاتيون_بوفير_SIZE` | `nkosi.communication.BUFFER_SIZE` | ثابت |
| `نكوسي_كومونيكاتيون_ترانسفير_ستاتوس_IN_بروجريس` | `nkosi.communication.TransferStatus.IN_PROGRESS` | ثابت |
| `نكوسي_كومونيكاتيون_ترانسفير_ستاتوس_بيندينج` | `nkosi.communication.TransferStatus.PENDING` | ثابت |
| `نكوسي_كومونيكاتيون_ترانسفير_ستاتوس_فيليد` | `nkosi.communication.TransferStatus.FAILED` | ثابت |
| `نكوسي_كومونيكاتيون_ترانسفير_ستاتوس_كومبليتيد` | `nkosi.communication.TransferStatus.COMPLETED` | ثابت |
| `نكوسي_كومونيكاتيون_مهلة` | `nkosi.communication.TIMEOUT` | ثابت |
