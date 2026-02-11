#!/usr/bin/env python3
"""
WinUI3 International Query
查询单个资源键在不同语言环境下的对应值
"""

import xml.etree.ElementTree as ET
import os
import argparse
import glob
from typing import Dict, List, Optional
import sys

class I18nQuery:
    def __init__(self, base_path: str = "Strings"):
        """
        初始化i18n查询器

        Args:
            base_path (str): .resw文件的基础路径，默认为"Strings"
        """
        self.base_path = base_path
        if not os.path.exists(base_path):
            raise FileNotFoundError(f"Base path not found: {base_path}")

    def get_supported_locales(self) -> List[str]:
        """
        获取支持的语言环境列表

        Returns:
            List[str]: 支持的语言环境代码列表
        """
        locales = []
        if os.path.exists(self.base_path):
            try:
                for item in os.listdir(self.base_path):
                    locale_path = os.path.join(self.base_path, item)
                    if os.path.isdir(locale_path):
                        resources_file = os.path.join(locale_path, "Resources.resw")
                        if os.path.exists(resources_file):
                            locales.append(item)
            except PermissionError:
                pass
        return sorted(locales)

    def get_resource_value(self, locale: str, resource_name: str) -> Optional[str]:
        """
        获取特定语言环境下指定资源键的值

        Args:
            locale (str): 语言环境代码 (如: en-US, zh-CN)
            resource_name (str): 资源键名 (如: LoginButton.Text)

        Returns:
            Optional[str]: 资源值，如果不存在返回None
        """
        resw_path = os.path.join(self.base_path, locale, "Resources.resw")

        if not os.path.exists(resw_path):
            return None

        try:
            tree = ET.parse(resw_path)
            root = tree.getroot()

            data = root.find(f".//data[@name='{resource_name}']")
            if data is not None:
                value_elem = data.find('value')
                return value_elem.text if value_elem is not None else None
        except (ET.ParseError, FileNotFoundError):
            pass

        return None

    def query_resource_all_locales(self, resource_name: str) -> Dict[str, str]:
        """
        查询指定资源键在所有支持语言环境下的值

        Args:
            resource_name (str): 资源键名

        Returns:
            Dict[str, str]: 字典，键为语言环境，值为对应的资源值
        """
        result = {}
        locales = self.get_supported_locales()

        for locale in locales:
            value = self.get_resource_value(locale, resource_name)
            if value is not None:
                result[locale] = value
            else:
                result[locale] = f"[Missing: {resource_name}]"

        return result

    def get_resource_info(self, resource_name: str) -> Dict[str, Dict[str, str]]:
        """
        获取指定资源键的详细信息

        Args:
            resource_name (str): 资源键名

        Returns:
            Dict[str, Dict[str, str]]: 包含详细信息的字典
        """
        locales = self.get_supported_locales()
        result = {
            'resource_name': resource_name,
            'supported_locales': locales,
            'translations': {},
            'completeness': 0,
            'missing_locales': []
        }

        total_locales = len(locales)
        found_count = 0

        for locale in locales:
            value = self.get_resource_value(locale, resource_name)
            if value is not None and value.strip():
                result['translations'][locale] = value
                found_count += 1
            else:
                result['missing_locales'].append(locale)

        result['completeness'] = (found_count / total_locales * 100) if total_locales > 0 else 0

        return result

    def list_all_resources(self) -> Dict[str, List[str]]:
        """
        列出所有资源键在不同语言环境下的存在情况

        Returns:
            Dict[str, List[str]]: 字典，键为资源键名，值为存在的语言环境列表
        """
        result = {}
        locales = self.get_supported_locales()

        # 收集所有资源键
        all_resources = set()
        for locale in locales:
            resw_path = os.path.join(self.base_path, locale, "Resources.resw")
            if os.path.exists(resw_path):
                try:
                    tree = ET.parse(resw_path)
                    root = tree.getroot()
                    for data in root.findall('.//data'):
                        all_resources.add(data.get('name'))
                except ET.ParseError:
                    pass

        # 统计每个资源键在哪些语言环境下存在
        for resource in sorted(all_resources):
            exists_in = []
            for locale in locales:
                if self.get_resource_value(locale, resource) is not None:
                    exists_in.append(locale)
            result[resource] = exists_in

        return result


def main():
    parser = argparse.ArgumentParser(description='查询WinUI3资源键在不同语言环境下的值')
    parser.add_argument('query', help='Command to execute (query)')
    parser.add_argument('resource_name', help='要查询的资源键名 (e.g., LoginButton.Text)', nargs='?')
    parser.add_argument('--base-path', default='Strings', help='.resw文件的基础路径 (默认: Strings)')
    parser.add_argument('--locales', help='指定语言环境，用逗号分隔 (如: en-US,zh-CN)')
    parser.add_argument('--info', action='store_true', help='显示资源的详细信息')
    parser.add_argument('--json', action='store_true', help='以JSON格式输出结果')
    parser.add_argument('--list-resources', action='store_true', help='列出所有资源键')
    parser.add_argument('--locale-list', action='store_true', help='显示支持的语言环境列表')

    args = parser.parse_args()

    try:
        query = I18nQuery(args.base_path)

        if args.locale_list:
            locales = query.get_supported_locales()
            print("支持的语言环境:")
            for locale in locales:
                print(f"  - {locale}")
            return

        if args.list_resources:
            resources = query.list_all_resources()
            if args.json:
                import json
                json_data = {resource: locales for resource, locales in resources.items()}
                print(json.dumps(json_data, ensure_ascii=False, indent=2))
            else:
                print("所有资源键及其存在的语言环境:")
                for resource, locales in resources.items():
                    print(f"{resource}: {len(locales)} languages")
            return

        if not args.resource_name:
            print("Error: resource_name is required unless using --list-resources or --locale-list")
            sys.exit(1)

        if args.locales:
            specified_locales = [l.strip() for l in args.locales.split(',')]
            # 只查询指定的语言环境
            result = {}
            for locale in specified_locales:
                value = query.get_resource_value(locale, args.resource_name)
                result[locale] = value if value is not None else f"[Missing: {args.resource_name}]"
        else:
            result = query.query_resource_all_locales(args.resource_name)

        if args.info:
            info = query.get_resource_info(args.resource_name)

            if args.json:
                import json
                print(json.dumps(info, ensure_ascii=False, indent=2))
            else:
                print(f"资源信息: {args.resource_name}")
                print("=" * 50)
                print(f"支持的语言环境: {', '.join(info['supported_locales'])}")
                print(f"翻译完成度: {info['completeness']:.1f}%")
                print(f"缺失语言: {', '.join(info['missing_locales'])}")
                print("\n翻译详情:")
                for locale, translation in info['translations'].items():
                    print(f"  {locale}: {translation}")
        else:
            if args.json:
                import json
                print(json.dumps(result, ensure_ascii=False, indent=2))
            else:
                print(f"资源键: {args.resource_name}")
                print("=" * 30)
                for locale, value in result.items():
                    print(f"{locale}: {value}")

    except FileNotFoundError as e:
        print(f"错误: {e}")
        sys.exit(1)
    except Exception as e:
        print(f"查询过程中发生错误: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()