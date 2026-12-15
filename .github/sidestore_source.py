"""Source SideStore de Prépa Basket (format AltStore 2) : la dernière IPA compilée.
Lancé par .github/workflows/ios.yml après le paquet ; écrit le JSON sur la sortie standard."""
import datetime
import json
import os

run = os.environ["RUN"]
repo = os.environ["GITHUB_REPOSITORY"]
raw = f"https://raw.githubusercontent.com/{repo}"
icon = f"{raw}/main/icon.png"
note = (os.environ.get("MSG") or "Nouvelle version").splitlines()[0][:200]

source = {
    "name": "Prépa Basket",
    "identifier": "fr.prepabasket.source",
    "subtitle": "L’app iPhone de Prépa Basket",
    "sourceURL": f"{raw}/ios-build/source.json",
    "iconURL": icon,
    "tintColor": "#5B3CFF",
    "apps": [{
        "name": "Prépa Basket",
        "bundleIdentifier": "fr.prepabasket.app",
        "developerName": "Prépa Basket",
        "subtitle": "Programme physique et basket",
        "localizedDescription": "Prépa Basket sur iPhone : le site toujours à jour, avec la ceinture cardio, le rameur "
                                "et la balance en Bluetooth, Face ID et les rappels de séance.",
        "iconURL": icon,
        "tintColor": "#5B3CFF",
        "category": "health",
        "versions": [{
            "version": f"1.1.{run}",
            "buildVersion": run,
            "date": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
            "localizedDescription": note,
            "downloadURL": f"https://github.com/{repo}/releases/download/v1.1.{run}/PrepaBasket.ipa",
            "size": os.path.getsize("PrepaBasket.ipa"),
            "minOSVersion": "15.0",
        }],
        "appPermissions": {
            "entitlements": [],
            "privacy": {
                "NSBluetoothAlwaysUsageDescription": "Ceinture cardio, rameur et balance.",
                "NSCameraUsageDescription": "Analyse des tirs, du dribble et des sauts.",
                "NSFaceIDUsageDescription": "Verrouiller Prépa Basket.",
                "NSPhotoLibraryUsageDescription": "Photo d’un repas.",
            },
        },
    }],
    "news": [],
}
print(json.dumps(source, ensure_ascii=False, indent=2))
