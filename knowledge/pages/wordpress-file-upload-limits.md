---
title: "WordPress 上传大小限制：php.ini、.htaccess、functions.php 与直接上传的边界"
created: 2026-12-23
updated: 2026-12-23
---

## 核心说明

文章讨论 WordPress 安装主题、插件或上传媒体时遇到“超过上传大小限制”的问题。原因是 WordPress 运行在 PHP 上，`php.ini` 的 `upload_max_filesize`、`post_max_size` 等默认值可能过小；文章比较了修改 `php.ini`、`.htaccess`、主题 `functions.php`、专用插件和绕过 PHP 直接上传等方案，并说明各方案的适用环境与失败边界。本页是作者在 WordPress/Docker/Apache 环境下的经验汇总，不构成所有主机的统一配置。

## 详细内容

### 修改 php.ini

`php.ini` 是 PHP 的全局配置，修改 `upload_max_filesize`、`post_max_size` 等会影响同一主机上的所有 PHP 脚本，影响面较大，通常需要管理员权限并重启 Web 服务器。作者一般不推荐在共享主机或 Docker 环境中直接修改容器内 `php.ini`；如果使用源码部署且拥有主机管理权限，可以把它作为一种直接方案，但应评估对其他应用的影响。

### 修改 .htaccess

`.htaccess` 是 Apache 的目录级配置文件，可以覆盖所在目录及子目录的配置。对使用 Apache 的源码部署，或使用 Apache 镜像的 Docker WordPress，在 WordPress 根目录的 `.htaccess` 中添加 PHP 上传限制配置，通常比修改全局 `php.ini` 影响面小。Docker 部署时应修改宿主机挂载到容器的 WordPress 目录，而不是进入容器手工改文件；作者认为这是 Docker 场景下较方便的方法。

该方案只适用于 Apache；如果 Web 服务器是 Nginx，`.htaccess` 不会生效，需要同时调整 PHP 配置和 Nginx 的相应配置并重启。文章中的具体配置行在当前摄入输入中没有保留，本页不补写。

### functions.php、专用插件与直接上传

在主题 `functions.php` 中使用 `ini_set()` 调整上传限制，或使用 “Increase Maximum Upload File Size”“WP Upload Size”等插件，都是尝试在 WordPress 层覆盖 PHP 限制的方法。作者提醒，这些方法不一定成功，因为上传限制最终仍受 PHP 和 Web 服务器配置约束；如果失败，应回到 `php.ini`/`.htaccess`/Nginx 配置层处理。

“绕过 PHP 直接上传”是作者列出的最后一种方法：从本质上说，WordPress 安装主题就是把 zip 上传到 `wp-content/themes/` 并解压，安装插件是上传到 `wp-content/plugins/` 并解压，媒体文件则进入 `wp-content/uploads/`。因此可以通过 FTP/SFTP、面板文件管理或主机文件系统直接上传并解压，从而绕过 PHP 上传限制。作者认为这种方法有效，但不适合无法访问文件系统的虚拟主机，也绕过了 WordPress 的上传流程，需要自行确认文件权限、目录位置和后续管理。

## 关键认识

- WordPress 上传限制主要来自 PHP 的 `upload_max_filesize`/`post_max_size`，不是 WordPress 自身独立设置。
- 修改 `php.ini` 影响面最大；`.htaccess` 适合 Apache/Docker，但对 Nginx 无效。
- `functions.php` 和专用插件只是尝试覆盖 PHP 限制，可能受主机或服务器配置限制而失败。
- 直接上传主题/插件/媒体到对应目录可以绕过 PHP 上传，但需要文件系统权限，并应确认解压、权限和后续管理流程。
- 当前摄入输入未保留具体配置代码，实际参数应以主机 PHP/Web 服务器配置为准。

## 来源与依据

- 个人原始文章：**《WordPress 上传文件大小超过php.ini限制问题的解决方案汇总》**，WordPress Post ID `12466`，原文 URL：`https://blog.tangwudi.com/technology/skill12466/`。本页依据原文对 `php.ini`、`.htaccess`、Nginx、`functions.php`、专用插件和直接上传的说明整理。
- 性质与范围：文章是作者在 WordPress/Docker/Apache 环境下的经验汇总；当前输入未保留完整配置行和截图，本页未补写或外部核实主机当前配置。

## 相关知识

- [WordPress 性能优化：缓存复用与内容交付](./wordpress-performance-optimization.md)：该页讨论 WordPress 运行环境；本页补充上传限制这一具体配置问题。
- [个人博客搭建：路线选择、WordPress 基础与 Argon 主题](./personal-blog-setup-and-argon-theme.md)：该页讨论主题/插件基础；本页补充安装主题/插件时可能遇到的上传限制。
- [Debian/Linux 磁盘空间清理：日志、Docker 镜像与 APT 缓存](./debian-disk-space-cleanup.md)：该页讨论主机空间；本页讨论上传限制和文件目录。
