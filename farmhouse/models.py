# from django.db import models
import requests
# # Create your models here.
from django.urls import reverse
from django.db import models
from django.core.exceptions import ValidationError
from datetime import datetime
import requests

from django.utils.text import slugify
from django.conf import settings

class Banner(models.Model):
    title = models.CharField(max_length=200 ,null=True ,blank=True)
    image = models.ImageField(upload_to='banners/' , null=True , blank=True)
    link = models.URLField(blank=True ,null=True)
    is_active = models.BooleanField(default=True)
    Slot_position = models.PositiveIntegerField(blank=True,null=True)
    
    def __str__(self):
        return self.title  or "banner" 

class Location(models.Model):
    name = models.CharField(max_length=100)  # Gachibowli, Moinabad
    slug = models.SlugField(unique=True)
    is_active = models.BooleanField(default=True)
    meta_title = models.CharField(max_length=255,blank=True,help_text="SEO title for search engines")
    meta_description = models.TextField( blank=True,help_text="Short description for SEO (150–160 chars)" )
    meta_keywords = models.CharField(max_length=255,blank=True, help_text="Comma separated keywords")
    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)


    def __str__(self):
        return self.name
    

class Amenity(models.Model):
    name = models.CharField(max_length=100)  # Swimming Pool, Lawn
    # icon = models.ImageField(upload_to='amenities/', blank=True, null=True)
    icon_class = models.CharField(
        max_length=100,
        help_text="Example: waves, bed, bath, car"
    )

    def __str__(self):
        return self.name

class FarmhouseFacilities(models.Model):
    name = models.CharField(max_length=100 ,null=True,blank=True)
    active = models.BooleanField(default=True)
    Slot_position = models.PositiveIntegerField(blank=True,null=True)
    
    def __str__(self):
        return self.name




class Thingstocarry(models.Model):
    name = models.CharField(max_length=2000)
    active = models.BooleanField(default=True)
    slot_position = models.PositiveIntegerField(blank=True,null=True)
    
    def __str__(self):
        return self.name



class Propertyrules(models.Model):
    name = models.CharField(max_length=2000)
    active = models.BooleanField(default=True)
    slot_position = models.PositiveIntegerField(blank=True,null=True)
    
    def __str__(self):
        return self.name









class Farmhouse(models.Model):
    
    user = models.ForeignKey( settings.AUTH_USER_MODEL, on_delete=models.CASCADE,
        related_name="farmhouses",
        # limit_choices_to={
        #     "is_staff": True
        # },
        null=True,blank=True
    )
    title = models.CharField(max_length=200)
    slug = models.SlugField(unique=True, blank=True)

    location = models.ForeignKey(
        Location,
        on_delete=models.SET_NULL,
        null=True,
        related_name='farmhouses'
    )
    
    
    check_in_time = models.TimeField( default="14:00", help_text="Example: 2:00 PM" )
    check_out_time = models.TimeField( default="11:00",  help_text="Example: 11:00 AM")
    
    
    
    phone_number = models.CharField(
        max_length=15,
        blank=True,
        null=True,
        help_text="e.g. 919876543210 or 9876543210. Leave blank for default."
    )
    
    
    whatsapp_clicks = models.PositiveIntegerField(default=0)
    call_clicks = models.PositiveIntegerField(default=0)
    
    address = models.CharField(max_length=300)
    distance_km = models.PositiveIntegerField(
        help_text="Distance from city in KM (e.g. 21)"
    )
    halls = models.PositiveIntegerField(default=1)
    bedrooms = models.PositiveIntegerField(default=4)
    ac_bedrooms = models.PositiveIntegerField(default=4)
    breakfast_dinner_available = models.BooleanField(default=False)
    food_menu = models.TextField(
    blank=True,
    null=True,
    help_text="Example: Morning: Idli,Dosa | Afternoon: Meals | Dinner: Chicken Curry"
    )
    amenities = models.ManyToManyField(
        Amenity,
        blank=True,
        related_name='farmhouses'
    )
    
    facilities = models.ManyToManyField(
        FarmhouseFacilities,
        blank=True,
        related_name='farmhouses_facility'
    )

    properyrules =  models.ManyToManyField(
        Propertyrules,
        blank=True,
        related_name='propertyrules'
    )
    thingstocarry =  models.ManyToManyField(
        Thingstocarry,
        blank=True,
        related_name='thingstocarry'
    )
    
    short_description = models.TextField(
        help_text="Shown in card view"
    )

    description = models.TextField(
        help_text="Full farmhouse details page"
    )
    extra_guest_count = models.PositiveIntegerField(default=0)
    guest_count = models.PositiveIntegerField(default=20)

    free_cancellation = models.BooleanField(default=True)

    price_per_day = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )
    weekend_days = models.JSONField(
    default=list,
    blank=True,
    help_text="Example: [5,6] for Fri & Sat"
    )
    
    Slot_position = models.PositiveIntegerField(blank=True,null=True)
    meta_title = models.CharField(max_length=255,blank=True,help_text="SEO title for search engines")
    meta_description = models.TextField( blank=True,help_text="Short description for SEO (150–160 chars)" )
    meta_keywords = models.CharField(max_length=255,blank=True, help_text="Comma separated keywords")
    
    map_embed = models.TextField(
    blank=True,
    null=True,
    help_text="Paste Google Maps embed iframe"
    )
    is_deleted = models.BooleanField(default=False)
    is_active = models.BooleanField(default=True)
    is_featured = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    commission_percentage = models.DecimalField(
        max_digits=5,
        decimal_places=2,
        default=10 ,
        null=True,blank=True
    )

    class Meta:
        ordering = ['-created_at']
    # def get_price_by_date(self, date):
    #     """
    #     date → datetime.date
    #     """
    #     pricing = self.pricing

    # #  SALE PRICE ALWAYS WINS
    #     if pricing.sale_price and pricing.sale_price > 0:
    #         return pricing.sale_price

    #     weekday = date.weekday()  # Monday=0, Sunday=6

    #     if weekday >= 5:  # Saturday, Sunday
    #         return self.pricing.weekend_price

    #     return self.pricing.normal_day_price
    
    
    def get_call_number(self):
        return (self.phone_number or "").strip()
    
    def get_price_by_date(self, date):

        offers_list = []

        # ============================
        # ✅ 1. DB OFFERS (FOR ALL)
        # ============================
        db_offers = self.offers.filter(
            start_date__lte=date,
            end_date__gte=date,
            is_sale=True
        )

        for o in db_offers:
            offers_list.append(float(o.price))

        # ============================
        # ✅ 2. VIVAAN API OFFERS
        # ============================
        if self.slug == "vivaan-farmhouse":
            try:
                import requests
                from datetime import datetime

                res = requests.get(
                    "https://vivaanfarmhouse.com/api/vivaan-offers/",
                    timeout=2
                )

                if res.status_code == 200:
                    data = res.json()

                    for o in data:
                        start = datetime.strptime(o["start_date"], "%Y-%m-%d").date()
                        end = datetime.strptime(o["end_date"], "%Y-%m-%d").date()

                        if start <= date <= end:
                            offers_list.append(float(o["price"]))

            except Exception as e:
                print("Vivaan API Error:", e)

        # ============================
        # ✅ 3. IF ANY OFFER → RETURN LOWEST
        # ============================
        if offers_list:
            return min(offers_list)

        # ============================
        # ✅ 4. NORMAL / WEEKEND
        # ============================
        pricing = self.pricing

        day = date.weekday()
        weekend_days = self.weekend_days or [5, 6]

        if day in weekend_days:
            return float(pricing.weekend_price)

        return float(pricing.normal_day_price)

    # def get_price_by_date(self, date):

    #     # ============================
    #     # 🔥 ONLY VIVAAN API (FOR VIVAAN)
    #     # ============================
    #     if self.slug == "vivaan-farmhouse":
    #         try:
    #             res = requests.get(
    #                 "https://vivaanfarmhouse.com/api/vivaan-offers/",
    #                 timeout=2
    #             )

    #             if res.status_code == 200:
    #                 data = res.json()

    #                 for o in data:
    #                     start = datetime.strptime(o["start_date"], "%Y-%m-%d").date()
    #                     end = datetime.strptime(o["end_date"], "%Y-%m-%d").date()

    #                     if start <= date <= end:
    #                         return float(o["price"])

    #         except Exception as e:
    #             print("Vivaan API Error:", e)


    #     # ============================
    #     # ✅ OTHER FARMHOUSES → DB OFFERS
    #     # ============================
    #     offer = self.offers.filter(
    #         start_date__lte=date,
    #         end_date__gte=date,
    #         is_sale=True
    #     ).order_by("price").first()

    #     if offer:
    #         return float(offer.price)


    #     # ============================
    #     # NORMAL / WEEKEND
    #     # ============================
    #     pricing = self.pricing

    #     day = date.weekday()
    #     weekend_days = self.weekend_days or [5,6]

    #     if day in weekend_days:
    #         return float(pricing.weekend_price)

    #     return float(pricing.normal_day_price)
    
    
    
    
    
    
    # def get_price_by_date(self, date):

    #     # ✅ 1. CHECK OFFER FIRST
    #     offer = self.offers.filter(
    #         start_date__lte=date,
    #         end_date__gte=date
    #     ).order_by("-is_sale", "price").first()

    #     if offer:
    #         return offer.price

    #     # ✅ 2. FALLBACK TO NORMAL PRICING
    #     pricing = self.pricing

    #     day = date.weekday()
    #     weekend_days = self.weekend_days or [5,6]  # default

    #     if day in weekend_days:
    #         return pricing.weekend_price

    #     return pricing.normal_day_price
    
        # weekday = date.weekday()
        # if weekday >= 5:
        #     return pricing.weekend_price

        # return pricing.normal_day_price
    
    
    def get_location(self, obj):
        if obj.location:
            return {
                "name": obj.location.name,
                "slug": obj.location.slug
            }
        return None
    
    def get_absolute_url(self):
        return reverse(
            "farmhouse_detail",
            args=[self.slug, self.location.slug]
        )
    def __str__(self):
        return self.title

    def save(self, *args, **kwargs):
        
        
        if not self.pk and self.user and self.user.farmhouse_user:

            limit = self.user.farmhouse_limit
            current = Farmhouse.objects.filter(user=self.user).count()

            if current >= limit:
                raise ValidationError(
                    f"This owner can only create {limit} farmhouses."
                )

        # if not self.pk and self.user:

        #     # Only check for farmhouse owners
        #     if self.user.farmhouse_user:

        #         limit = self.user.farmhouse_limit

        #         current_count = Farmhouse.objects.filter(user=self.user).count()

        #         if current_count >= limit:
        #             raise ValidationError(
        #                 f"This owner can only create {limit} farmhouses."
        #             )

        if not self.slug:
            self.slug = slugify(self.title)
        super().save(*args, **kwargs)

class FarmhouseOfferPricing(models.Model):
    farmhouse = models.ForeignKey(
        Farmhouse,
        on_delete=models.CASCADE,
        related_name="offers"
    )

    start_date = models.DateField()
    end_date = models.DateField()

    price = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    is_sale = models.BooleanField(default=True)

    title = models.CharField(
        max_length=100,
        blank=True,
        null=True,
        help_text="Example: New Year Offer"
    )

    def __str__(self):
        return f"{self.farmhouse.title} - {self.title}"




class FarmhousePricing(models.Model):
    DAY_TYPE_CHOICES = (
        ('normal', 'Normal Day'),
        ('weekend', 'Weekend'),
    )

    farmhouse = models.OneToOneField(
        Farmhouse,
        on_delete=models.CASCADE,
        related_name='pricing'
    )
    # 
    sale_price = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        null=True,
        blank=True,
        help_text="Optional sale price. Overrides all prices."
    )
    normal_day_price = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        help_text="Monday to Friday price"
    )

    weekend_price = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        help_text="Saturday & Sunday price"
    )

    extra_guest_price = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        default=0,
        help_text="Price per extra guest (optional)"
    )

    def __str__(self):
        return f"{self.farmhouse.title} Pricing"





class FarmhouseImage(models.Model):
    farmhouse = models.ForeignKey(
        Farmhouse,
        on_delete=models.CASCADE,
        related_name='images'
    )

    image = models.ImageField(upload_to='farmhouses/')
    is_primary = models.BooleanField(default=False)

    def __str__(self):
        return self.farmhouse.title




class HomePopup(models.Model):

    image = models.ImageField(
        upload_to="popup/",
        help_text="Upload popup banner image"
    )
    location = models.ForeignKey(
        Location,
        on_delete=models.CASCADE,
        null=True,
        blank=True,
        related_name="popups"
    )

    farmhouse = models.ForeignKey(
        Farmhouse,
        on_delete=models.CASCADE,
        null=True,
        blank=True,
        related_name="popups"
    )

    is_active = models.BooleanField(
        default=True
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return "Homepage Popup"








from django.db import models


class FAQ(models.Model):
    question = models.CharField(max_length=255)
    answer = models.TextField()
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["id"]
        verbose_name = "FAQ"
        verbose_name_plural = "FAQs"

    def __str__(self):
        return self.question





class TouristPlace(models.Model):
    title = models.CharField(
        max_length=150,
        help_text="Example: Ramoji Film City"
    )

    image = models.ImageField(
        upload_to="tourist_places/",
        help_text="Upload place image"
    )

    subtitle = models.CharField(
        max_length=100,
        blank=True,
        null=True,
        help_text="Example: 0 Tour / Nearby Attraction"
    )

    is_active = models.BooleanField(default=True)

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]
        verbose_name = "Tourist Place"
        verbose_name_plural = "Tourist Places"

    def __str__(self):
        return self.title

