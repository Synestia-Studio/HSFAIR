# - Import Configuration File
from .Configs import *
# - Import Utils File
from.Utils import *

class HypixelAPI:
    # - Method to Initialize Hypixel Client
    def __init__(self, api_key = HYPIXEL_API_KEY):
        # --------------------- #
        # -- | PLAYER DATA | -- #
        # --------------------- #
        class HypixelPlayer:
            # - Method to Initialize Player Object
            def __init__(self):
                # - Data
                self.data = None
                # - UUID
                self.uuid = None
                # - Display Name
                self.username = None
                # - Last Login
                self.last_login = None
                # - First Login
                self.first_login = None
                # - Last Logout
                self.last_logout = None
                # - Complete Data
                self.complete_data = None
                # - Skyblock Profiles
                self.skyblock_profiles = None
            # - Method to Set Player's Data
            def METHOD_SET_DATA(self):
                print(json.dumps(self.complete_data, indent=4))
                with open("Vematoo.json", "w", encoding="utf-8") as f:
                    json.dump(self.complete_data, f, indent=4)
                # - Set UUID
                # self.uuid = self.complete_data["player"]["uuid"]
                # # - Set Login/Logout Info
                # self.last_login = self.complete_data["player"]["lastLogin"]
                # self.last_logout = self.complete_data["player"]["lastLogout"]
                # self.first_login = self.complete_data["player"]["firstLogin"]
                # # - Set User Info
                # self.username = self.complete_data["player"]["displayname"]
                self.skyblock_profiles = [
                    p["profile_id"]
                    for p in self.complete_data["player"]["stats"]["SkyBlock"]["profiles"].values()
                ]
                # - Set Data
                self.data = {
                    "uuid" : self.uuid,
                    "username" : self.username,
                    "last_login" : self.last_login,
                    "last_logout" : self.last_logout,
                    "first_login" : self.first_login,
                    "skyblock_profiles" : self.skyblock_profiles
                }
                # - Return Data
                return self.data
        # ----------------------- #
        # -- | SkyBlock Data | -- #
        # ----------------------- #
        class HypixelSkyblock:
            # - Skyblock Profile
            class Profile:
                # - Method to Initialize Profile Object
                def __init__(self):
                    # - Island Bank
                    class IslandBank:
                        # - Method to Initialize IslandBank Object
                        def __init__(self):
                            # - Balance
                            self.balance = None
                            # - Transactions
                            self.transactions = None
                            # - Total Transactions
                            self.total_transactions = -1
                            # - Total Deposit
                            self.total_deposit = 0
                            # - Total Withdraw
                            self.total_withdraw = 0
                            # - Total Deposit Count
                            self.total_deposit_count = 0
                            # - Total Withdraw Count
                            self.total_withdraw_count = 0
                            # - Player Deposits
                            self.player_deposits = {}
                            # - Player Withdraws
                            self.player_withdraws = {}
                            # - Top Deposit Players
                            self.top_deposit_players = []
                            # - Top Withdraw Players
                            self.top_withdraw_players = []
                            # - Net Change
                            self.net_change = 0
                            # - Revenue
                            self.revenue = 0
                            # - Daily Stats
                            self.daily = {}
                            # - Weekly Stats
                            self.weekly = {}
                            # - Monthly Stats
                            self.monthly = {}
                            # - Daily Average
                            self.daily_avg = None
                            # - Weekly Average
                            self.weekly_avg = None
                            # - Monthly Average
                            self.monthly_avg = None
                    # - Island Bank Object
                    self.bank = IslandBank()
                    # - Data
                    self.data = None
                    # - Complete Data
                    self.complete_data = None
                    # - Island Members
                    self.island_members = []
                # - Method to Set Skyblock's Data
                def METHOD_SET_DATA(self):
                    # - Set Island Members
                    self.island_members = [
                        {
                            "bank_account": m.get("profile", {}).get("bank_account", 0.0),
                            "purse": m.get("currencies", {}).get("coin_purse", 0.0),
                            "first_join": m.get("profile", {}).get("first_join"),
                            "has_cookie": m.get("profile", {}).get("cookie_buff_active", False),
                            "player_id": m.get("player_id"),
                            "pets": [
                                {
                                    "type": p.get("type"),
                                    "exp": p.get("exp", 0),
                                    "active": p.get("active", False),
                                    "tier": p.get("tier")
                                }
                                for p in m.get("pets_data", {}).get("pets", [])
                            ],
                            "ah_spent": m.get("player_stats", {}).get("auctions", {}).get("gold_spent", 0.0),      
                            "ah_earned": m.get("player_stats", {}).get("auctions", {}).get("gold_earned", 0.0)
                        }
                        for m in self.complete_data["profile"]["members"].values()
                    ]
                    # - Island Bank
                    self.bank.balance = self.complete_data["profile"]["banking"]["balance"]
                    # - Set Transactions
                    self.bank.transactions = self.complete_data["profile"]["banking"]["transactions"]
                    # - Set Total Transactions
                    self.bank.total_transactions = len(self.bank.transactions)
                    # - Analyze Transactions
                    for t in self.bank.transactions:
                        # - Set Amount
                        amount = float(t.get("amount", 0))
                        # - Set Action
                        action = t.get("action")
                        # - Handle Players Name
                        raw_player = t.get("initiator_name")
                        if not raw_player:
                            player = "UNIDENTIFIED"
                        else:
                            player = raw_player[2:]
                        # - Check if Transaction is Deposit
                        if action == "DEPOSIT":
                            self.bank.total_deposit += amount
                            self.bank.total_deposit_count += 1
                            if player in self.bank.player_deposits:
                                self.bank.player_deposits[player] += amount
                            else:
                                self.bank.player_deposits[player] = amount
                        # - Check if Transaction is Withdraw
                        elif action == "WITHDRAW":
                            self.bank.total_withdraw += amount
                            self.bank.total_withdraw_count += 1
                            if player in self.bank.player_withdraws:
                                self.bank.player_withdraws[player] += amount
                            else:
                                self.bank.player_withdraws[player] = amount
                    # - Calculate Top Deposit Players
                    self.bank.top_deposit_players = sorted(
                        self.bank.player_deposits.items(),
                        key=lambda x: x[1],
                        reverse=True
                    )[:5]
                    # - Calculate Top Withdraw Players
                    self.bank.top_withdraw_players = sorted(
                        self.bank.player_withdraws.items(),
                        key=lambda x: x[1],
                        reverse=True
                    )[:5]
                    # - Calculate Net Change
                    self.bank.net_change = self.bank.total_deposit - self.bank.total_withdraw
                    # - Calculate Revenue
                    self.bank.revenue = self.bank.total_deposit + self.bank.total_withdraw
                    # - Method to Compute Averages
                    def _METHOD_COMPUTE_AVERAGES(bucket):
                        periods = len(bucket)

                        if periods == 0:
                            return {
                                "avg_deposit": 0,
                                "avg_withdraw": 0,
                                "avg_net": 0
                            }

                        total_deposit = sum(v["deposit_value"] for v in bucket.values())
                        total_withdraw = sum(v["withdraw_value"] for v in bucket.values())

                        return {
                            "avg_deposit": total_deposit / periods,
                            "avg_withdraw": total_withdraw / periods,
                            "avg_net": (total_deposit - total_withdraw) / periods
                        }
                    # - Calculate Stats
                    for t in self.bank.transactions:
                        # - Convert Timestamp
                        dt = ts_to_dt(t["timestamp"])
                        # - Define Keys
                        day_key = dt.strftime("%Y-%m-%d")
                        week_key = f"{dt.year}-W{dt.isocalendar().week}"
                        month_key = dt.strftime("%Y-%m")
                        # - Set Amount / Action
                        amount = float(t.get("amount", 0))
                        action = t.get("action")
                        # - Helper function to ensure bucket exists
                        def ensure(bucket, key):
                            if key not in bucket:
                                bucket[key] = {
                                    "deposit_value": 0.0,
                                    "withdraw_value": 0.0,
                                    "deposit_count": 0,
                                    "withdraw_count": 0
                                }
                        # - Ensure all buckets exist
                        ensure(self.bank.daily, day_key)
                        ensure(self.bank.weekly, week_key)
                        ensure(self.bank.monthly, month_key)
                        # - Update all buckets
                        for bucket, key in [
                            (self.bank.daily, day_key),
                            (self.bank.weekly, week_key),
                            (self.bank.monthly, month_key)
                        ]:
                            if action == "DEPOSIT":
                                bucket[key]["deposit_value"] += amount
                                bucket[key]["deposit_count"] += 1

                            elif action == "WITHDRAW":
                                bucket[key]["withdraw_value"] += amount
                                bucket[key]["withdraw_count"] += 1
                    # - Method to Compute Periods Net Change
                    def _METHOD_COMPUTE_NET_CHANGE(bucket):
                        return {
                            k: {
                                **v,
                                "net_change": v["deposit_value"] - v["withdraw_value"]
                            }
                            for k, v in bucket.items()
                        }
                    # - Calculate Daily Net Change
                    self.bank.daily = _METHOD_COMPUTE_NET_CHANGE(self.bank.daily)
                    self.bank.daily_avg = _METHOD_COMPUTE_AVERAGES(self.bank.daily)
                    # - Calculate Weekly Net Change
                    self.bank.weekly = _METHOD_COMPUTE_NET_CHANGE(self.bank.weekly)
                    self.bank.weekly_avg = _METHOD_COMPUTE_AVERAGES(self.bank.weekly)
                    # - Calculate Monthly Net Change
                    self.bank.monthly = _METHOD_COMPUTE_NET_CHANGE(self.bank.monthly)
                    self.bank.monthly_avg = _METHOD_COMPUTE_AVERAGES(self.bank.monthly)
                    # - Create Charts Directory
                    os.makedirs("charts", exist_ok = True)
                    os.makedirs("charts/island", exist_ok = True)
                    # - Plot Net Change
                    self.METHOD_PLOT_NET_CHANGE(
                        self.bank.daily,
                        "Daily Net Change",
                        "charts/island/daily_net_change.png"
                    )
                    self.METHOD_PLOT_NET_CHANGE(
                        self.bank.weekly,
                        "Weekly Net Change",
                        "charts/island/weekly_net_change.png"
                    )
                    self.METHOD_PLOT_NET_CHANGE(
                        self.bank.monthly,
                        "Monthly Net Change",
                        "charts/island/monthly_net_change.png"
                    )
                    # - Plot Deposits / Withdraws
                    self.METHOD_PLOT_DEPOSIT_WITHDRAW(
                        self.bank.daily,
                        "Daily Deposits / Withdraws",
                        "charts/island/daily_deposit_withdraw.png"
                    )
                    self.METHOD_PLOT_DEPOSIT_WITHDRAW(
                        self.bank.weekly,
                        "Weekly Deposits / Withdraws",
                        "charts/island/weekly_deposit_withdraw.png"
                    )
                    self.METHOD_PLOT_DEPOSIT_WITHDRAW(
                        self.bank.monthly,
                        "Monthly Deposits / Withdraws",
                        "charts/island/monthly_deposit_withdraw.png"
                    )
                # - Method to Plot Net Change
                def METHOD_PLOT_NET_CHANGE(self, data, title, filename):
                    if not data:
                        return
                    keys = sorted(data.keys())
                    values = [data[k]["net_change"] for k in keys]
                    fig, ax = plt.subplots(figsize=(12, 6))
                    ax.plot(keys, values, marker="o", linewidth=2)
                    ax.set_title(title)
                    ax.set_xlabel("Period")
                    ax.set_ylabel("Coins")
                    ax.grid(True, alpha=0.3)
                    plt.xticks(rotation=45)
                    plt.tight_layout()
                    plt.savefig(
                        filename,
                        dpi=300,
                        bbox_inches="tight",
                        facecolor=fig.get_facecolor()
                    )
                    plt.close()
                # - Method to Plot Deposits and Withdraws
                def METHOD_PLOT_DEPOSIT_WITHDRAW(self, data, title, filename):
                    if not data:
                        return
                    keys = sorted(data.keys())
                    deposits = [data[k]["deposit_value"] for k in keys]
                    withdraws = [data[k]["withdraw_value"] for k in keys]
                    fig, ax = plt.subplots(figsize=(12, 6))
                    ax.plot(keys, deposits, marker="o", linewidth=2, label="Deposits")
                    ax.plot(keys, withdraws, marker="o", linewidth=2, label="Withdraws")
                    ax.set_title(title)
                    ax.set_xlabel("Period")
                    ax.set_ylabel("Coins")
                    ax.legend()
                    ax.grid(True, alpha=0.3)
                    plt.xticks(rotation=45)
                    plt.tight_layout()
                    plt.savefig(
                        filename,
                        dpi=300,
                        bbox_inches="tight",
                        facecolor=fig.get_facecolor()
                    )
                    plt.close()
            # - Skyblock Auctions
            class Auctions:
                # - Method to Initialize Auctions Object
                def __init__(self):
                    self.complete_data = None
                    self.success = None
                    self.page = None
                    self.total_pages = None
                    self.total_auctions = None
                    self.last_updated = None
                    self.auctions = []
                    self.data = None
                def METHOD_SET_DATA(self):
                    if not self.complete_data:
                        return None

                    self.success = self.complete_data.get("success", False)
                    self.page = self.complete_data.get("page", 0)
                    self.total_pages = self.complete_data.get("totalPages", 0)
                    self.total_auctions = self.complete_data.get("totalAuctions", 0)
                    self.last_updated = self.complete_data.get("lastUpdated")

                    self.auctions = self.complete_data.get("auctions", [])

                    self.data = {
                        "success": self.success,
                        "page": self.page,
                        "total_pages": self.total_pages,
                        "total_auctions": self.total_auctions,
                        "last_updated": self.last_updated,
                        "auctions": self.auctions
                    }

                    return self.data
            class Bazaar:
                def __init__(self):
                    self.complete_data = None

                    self.success = None
                    self.last_updated = None

                    # raw products map
                    self.products = {}

                    # cleaned output
                    self.data = None

                def METHOD_SET_DATA(self):
                    if not self.complete_data:
                        return None

                    self.success = self.complete_data.get("success", False)
                    self.last_updated = self.complete_data.get("lastUpdated")

                    self.products = self.complete_data.get("products", {})

                    self.data = {
                        "success": self.success,
                        "last_updated": self.last_updated,
                        "products": self.products
                    }

                    return self.data
            # - Method to Initialize HypixelSkyblock Object
            def __init__(self):
                # - Profile Object
                self.profile = self.Profile()
                # - Skills Object
                self.auctions = self.Auctions()
                self.bazaar = self.Bazaar()
        # - API Key
        self.api_key = api_key
        # - Hypixel Player Object
        self.player = HypixelPlayer()
        # - Hypixel Skyblock Object
        self.skyblock = HypixelSkyblock()
        # - Request Start Time
        self.start_time = None
        # - Request End Time
        self.end_time = None
        # - Request Duration
        self.duration = None
    # - Method to Get Data from API
    def _METHOD_GET_DATA(self, endpoint: str, **params):
        # - Set API Key
        params["key"] = self.api_key
        # - Set Start Time
        self.start_time = time.time()
        # - Get Data
        response = requests.get(
            f"{HYPIXEL_BASE_URL}/{endpoint}",
            params = params,
            timeout = 15
        )
        # - Set End Time
        self.end_time = time.time()
        # - Set Duration
        self.duration = round(self.end_time - self.start_time, 3)
        # - Check Error
        response.raise_for_status()
        # - Return Data
        return response.json()
    # - Method to Get Player's Data
    def get_player(self, uuid: str = MINECRAFT_PERSONAL_UUID):
        # - Get Players Data
        self.player.complete_data = self._METHOD_GET_DATA(
            "player",
            uuid = uuid
        )
        # - Refine Player's Data
        self.player.METHOD_SET_DATA()
        # - Return Data
        return self.player.data
    # - Method to Get SkyBlock's Profile Data
    def get_skyblock_profile(self, profile_id: str):
        # - Get Skyblock Data According to User's Profile
        self.skyblock.profile.complete_data = self._METHOD_GET_DATA(
            "skyblock/profile",
            profile = profile_id
        )
        # - Refine Skyblock's Data
        self.skyblock.profile.METHOD_SET_DATA()
        # - Return Data
        return self.skyblock.profile.data
    def get_auctions(self, page: int = 0):
        self.skyblock.auctions.complete_data = self._METHOD_GET_DATA(
            "skyblock/auctions",
            page=page
        )
        with open("auctions_page_0.json", "w", encoding="utf-8") as f:
            json.dump(self.skyblock.auctions.complete_data, f, indent=4)

        self.skyblock.auctions.METHOD_SET_DATA()

        return self.skyblock.auctions.data
    def get_bazaar(self):
        self.skyblock.bazaar.complete_data = self._METHOD_GET_DATA(
            "skyblock/bazaar",
        )
        with open("bazaar.json", "w", encoding="utf-8") as f:
            json.dump(self.skyblock.bazaar.complete_data, f, indent=4)

        self.skyblock.bazaar.METHOD_SET_DATA()

        return self.skyblock.bazaar.data
