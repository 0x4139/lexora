# Fixture: WordPress / WooCommerce shop

Tiny WordPress tree. Plugins are detected from `wp-content/plugins/<slug>` and their
`Plugin Name:` header only — plugin code, `wp-content/uploads` and WordPress core
(`wp-includes`, `wp-admin`) are never scanned (they contain decoy URLs that must not match).
The theme is custom code and is scanned.

| Signal | Where |
|---|---|
| `ecommerce.woocommerce` | `wp-content/plugins/woocommerce` |
| `payments.netopia` | `wp-content/plugins/netopia-payments` |
| `newsletter.mailchimp` | `wp-content/plugins/mailchimp-for-wp` |
| `consent.complianz` | `wp-content/plugins/complianz-gdpr` |
| `shipping.fan_courier` | `wp-content/plugins/fan-courier` |
| `invoicing.smartbill` | `wp-content/plugins/smartbill-facturare-si-gestiune` |
| `forms.contact` | `wp-content/plugins/contact-form-7` |
| `analytics.google_tag_manager` | `wp-content/themes/magazin/functions.php` |
| `embeds.google_fonts` | `wp-content/themes/magazin/functions.php` |
| `advertising.meta_pixel` | `wp-content/themes/magazin/functions.php` |
| `chat.smartsupp` | `wp-content/themes/magazin/footer.php` |
| `ugc.comments` | `wp-content/themes/magazin/single.php` |
