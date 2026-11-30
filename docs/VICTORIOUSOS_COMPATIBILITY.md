# OnePlus 7T recovery tree compatibility gate

This imported `Android-11` TWRP device tree is intended only for **`hotdogb`**, the OnePlus 7T. It is not the VictoriousOS LineageOS 24 ROM device tree.

The previous `TARGET_OTA_ASSERT_DEVICE := hotdogb,hotdog,hotdogg` matched closely related but different OnePlus 7T-family products. This repo now restricts the assertion to `hotdogb` to avoid mistakenly allowing recovery updates on a 7T Pro or 5G Pro. A real hardware identity/partition check is still required.

The inherited `PLATFORM_SECURITY_PATCH := 2099-12-31` and `VENDOR_SECURITY_PATCH := 2099-12-31` values were fabricated future patch declarations. They were removed. A boot image's claimed patch date must not be used as evidence of actual security fixes, firmware or decryption compatibility. Decryption should be tested against actual firmware, not forced by future-date spoofing.

This tree includes a prebuilt kernel and Qualcomm blobs from an older recovery base. Do not copy its kernel/ramdisk or proprietary blobs directly into a newer VictoriousOS ROM build without source/firmware verification, licensing review, and separate builds.

No recovery image is verified on hardware. Before testing, validate exact model and slot topology, save original boot/recovery images, use temporary boot only if supported, and verify decryption, sideload, backup and rollback.

See [VictorRecovery](https://github.com/Victorious93/VictorRecovery) and [VictoriousOS](https://github.com/Victorious93/VictoriousOS) for their distinct build/release status.
