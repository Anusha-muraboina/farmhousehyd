
from django import forms
from farmhouse.models import *
from decimal import Decimal

from django import forms
from booking.models import BlockedDate ,Booking
from django import forms
from farmhouse.models import Farmhouse 
from booking.models import FarmhousePaymentPolicy
import json
INPUT_CLASS = (
    "w-full px-4 py-3 border border-gray-300 rounded-xl "
    "bg-white text-gray-800 "
    "focus:outline-none focus:ring-2 focus:ring-orange-400 "
    "focus:border-orange-400 transition"
)
TEXTAREA_CLASS = (
    "w-full px-4 py-3 border border-gray-300 rounded-xl "
    "bg-white text-gray-800 resize-none "
    "focus:outline-none focus:ring-2 focus:ring-orange-400 "
    "focus:border-orange-400 transition"
)


# form-control-lg
INPUT_CLASS = "form-control "
TEXTAREA_CLASS = "form-control "

class FarmhousePricingForm(forms.ModelForm):
    class Meta:
        model = FarmhousePricing
        fields = [
            "normal_day_price",
            "weekend_price",
            "extra_guest_price",
        ]

        widgets = {
            "normal_day_price": forms.NumberInput(attrs={"class": INPUT_CLASS}),
            "weekend_price": forms.NumberInput(attrs={"class": INPUT_CLASS}),
            "extra_guest_price": forms.NumberInput(attrs={"class": INPUT_CLASS}),
        }
class FarmhouseImageForm(forms.ModelForm):
    class Meta:
        model = FarmhouseImage
        fields = ["image", "is_primary"]

        widgets = {
            "image": forms.FileInput(attrs={
                "class": "form-control"
            }),
            "is_primary": forms.CheckboxInput(attrs={
                "class": "form-check-input"
            }),
        }
        
class FarmhouseForm(forms.ModelForm):
    weekend_days = forms.CharField(
        required=False,
        widget=forms.TextInput(attrs={
            "class": "form-control",
            "placeholder": "[5,6] (Sat, Sun)"
        }),
        help_text="Enter like [5,6] for Sat & Sun"
    )
    class Meta:
        model = Farmhouse
        exclude = ("user", "slug", "created_at")

        widgets = {
            "title": forms.TextInput(attrs={
                "class": "form-control ",
                "placeholder": "Enter farmhouse title"
            }),
            "location": forms.Select(attrs={
                "class": "form-select "
            }),
            "address": forms.TextInput(attrs={
                "class": "form-control",
                "placeholder": "Full address"
            }),
            "distance_km": forms.NumberInput(attrs={
                "class": "form-control"
            }),
            "bedrooms": forms.NumberInput(attrs={
                "class": "form-control"
            }),
            "halls": forms.NumberInput(attrs={
                "class": "form-control"
            }),
            "ac_bedrooms": forms.NumberInput(attrs={
                "class": "form-control"
            }),
            
            
            
           "map_embed": forms.Textarea(attrs={"class": "form-control", "rows": 3}),
           

            # "guest_count": forms.NumberInput(attrs={
            #     "class": "form-control"
            # }),
            # "amenities": forms.SelectMultiple(attrs={
            #     "class": "form-select",
            #     "style": "height:120px"
            # }),
            "amenities": forms.CheckboxSelectMultiple(),
            "thingstocarry": forms.CheckboxSelectMultiple(),
            "properyrules": forms.CheckboxSelectMultiple(),
            "facilities": forms.CheckboxSelectMultiple(),
            
            "guest_count": forms.NumberInput(attrs={"class": "form-control"}),
            "extra_guest_count": forms.NumberInput(attrs={"class": "form-control"}),
            "commission_percentage": forms.NumberInput(attrs={"class": "form-control"}),
            
            "meta_title": forms.TextInput(attrs={"class": "form-control"}),
            "meta_description": forms.Textarea(attrs={"class": "form-control", "rows": 3}),
            "meta_keywords": forms.TextInput(attrs={"class": "form-control"}),
            
            "short_description": forms.Textarea(attrs={
                "class": "form-control",
                "rows": 10
            }),
            "description": forms.Textarea(attrs={
                "class": "form-control",
                "rows": 15
            }),
            "price_per_day": forms.NumberInput(attrs={
                "class": "form-control"
            }),
            "free_cancellation": forms.CheckboxInput(attrs={
                "class": "form-check-input"
            }),
            
            "is_active": forms.CheckboxInput(attrs={"class": "form-check-input"}),
            "is_featured": forms.CheckboxInput(attrs={"class": "form-check-input"}),
            
                        # ✅ Slot Position
            "Slot_position": forms.NumberInput(attrs={
                "class": "form-control",
                "placeholder": "Enter slot position"
            }),
            
                                    # ✅ Check-in / Check-out time
            "check_in_time": forms.TimeInput(
                attrs={"class": "form-control", "type": "time"}
            ),
            "check_out_time": forms.TimeInput(
                attrs={"class": "form-control", "type": "time"}
            ),
            
        }
    def clean_weekend_days(self):
        data = self.cleaned_data.get("weekend_days")

        if not data:
            return [5, 6]  # default

        try:
            parsed = json.loads(data)

            if not isinstance(parsed, list):
                raise forms.ValidationError("Must be a list like [5,6]")

            return [int(x) for x in parsed]

        except Exception:
            raise forms.ValidationError("Invalid format. Example: [5,6]")
        
        

from django import forms
from coupon.models import Coupon


class OwnerCouponForm(forms.ModelForm):

    class Meta:
        model = Coupon

        exclude = (
            "farmhouse",
            "created_at",
        )

        widgets = {

            "start_date": forms.DateInput(
                attrs={"type": "date", "class": "form-control"}
            ),

            "end_date": forms.DateInput(
                attrs={"type": "date", "class": "form-control"}
            ),
        }




# class BlockedDateForm(forms.ModelForm):

#     class Meta:
#         model = BlockedDate
#         fields = "__all__"

#         widgets = {
#             "start_date": forms.TextInput(attrs={"class":"form-control"}),
#             "end_date": forms.TextInput(attrs={"class":"form-control"}),
#             "reason": forms.TextInput(attrs={"class":"form-control"}),
#         }

from django import forms
from booking.models import BlockedDate

class BlockedDateForm(forms.ModelForm):

    class Meta:
        model = BlockedDate
        fields = "__all__"

        widgets = {
            "farmhouse": forms.Select(attrs={"class": "form-select"}),
            "start_date": forms.TextInput(attrs={"class":"form-control"}),
            "end_date": forms.TextInput(attrs={"class":"form-control"}),
            "reason": forms.TextInput(attrs={"class":"form-control"}),
        }

    def __init__(self, *args, **kwargs):
        user = kwargs.pop("user", None)
        super().__init__(*args, **kwargs)

        if user:
            self.fields["farmhouse"].queryset = user.farmhouses.all()



# forms.py

class FarmhousePaymentPolicyForm(forms.ModelForm):
    class Meta:
        model = FarmhousePaymentPolicy
        fields = "__all__"


# class ownerBookingForm(forms.ModelForm):
#     class Meta:
#         model = Booking   # 🔥 THIS WAS MISSING
#         fields = "__all__"
#     def __init__(self, *args, **kwargs):
#         user = kwargs.pop("user", None)
#         super().__init__(*args, **kwargs)

#         if user:
#             # 🔥 ONLY THIS OWNER'S FARMHOUSES
#             self.fields["farmhouse"].queryset = Farmhouse.objects.filter(user=user)
#         # if user and not user.is_superuser:
#         #     self.fields["farmhouse"].queryset = Farmhouse.objects.filter(user=user)
        
from django.contrib.auth import get_user_model   
User = get_user_model()

# class ownerBookingForm(forms.ModelForm):
    
#     guest_password = forms.CharField(
#         required=False,
#         widget=forms.PasswordInput(attrs={
#             "class": "form-control",
#             "placeholder": "Enter password for new user"
#         })
#     )


#     class Meta:
#         model = Booking

#         exclude = [
#             "booking_id",
#             "transaction_id",
#             "payment_id",
#             "confirmation_email_sent_at",
#             "cancelled_at",
#             "created_at",
#             "sub_total",
#             "tax_price",
#             "disc_price",
#             "total_amount",
#             "remaining_amount",
#         ]

#         widgets = {
#             # ⭐ NO type="date"
#             "check_in": forms.TextInput(),
#             "check_out": forms.TextInput(),
#         }

#     ###################################
#     # AUTO APPLY BOOTSTRAP
#     ###################################
#     def __init__(self, *args, **kwargs):
#         user = kwargs.pop("user", None)
#         super().__init__(*args, **kwargs)
#         # 🔥 FILTER FARMHOUSES HERE
#         if user:
#             self.fields["farmhouse"].queryset = Farmhouse.objects.filter(user=user)

#                        # 🔥 Only owner's coupons
#             # 🔥 Only coupons of owner's farmhouses
#             self.fields["coupon_applied"].queryset = Coupon.objects.filter(
#                 farmhouse__user=user,
#                 is_active=True
#             )
            
#                 ###################################
#             # ✅ FILTER ONLY NORMAL USERS 
#             ###################################
#         if "user" in self.fields:
#             self.fields["user"].queryset = User.objects.filter(
#                 is_staff=False,
#             is_superuser=False
#             )

#         for field_name, field in self.fields.items():

#             if isinstance(field.widget, forms.CheckboxInput):
#                 field.widget.attrs["class"] = "form-check-input"

#             elif isinstance(field.widget, forms.Select):
#                 field.widget.attrs["class"] = "form-select"

#             else:
#                 field.widget.attrs["class"] = "form-control"

#         ##################################################
#         # ⭐ MAKE DATE FIELDS READONLY (BEST PRACTICE)
#         ##################################################

#         self.fields["check_in"].widget.attrs.update({
#             "readonly": "readonly",
#             "placeholder": "Select check-in"
#         })

#         self.fields["check_out"].widget.attrs.update({
#             "readonly": "readonly",
#             "placeholder": "Select check-out"
#         })
#         self.fields["special_requests"].widget = forms.Textarea(attrs={
#             "rows": 3,
#             "class": "form-control",
#             "placeholder": "Enter special requests"
#         })


from django import forms
from django.contrib.auth import get_user_model
from django.db import transaction
from django.utils.text import slugify
from django.utils.crypto import get_random_string

from booking.models import Booking # Adjust Coupon import if it is in another app


User = get_user_model()


class ownerBookingForm(forms.ModelForm):

    guest_password = forms.CharField(
        required=False,
        widget=forms.PasswordInput(attrs={
            "class": "form-control",
            "placeholder": "Enter password",
        }),
        label="Password"
    )

    class Meta:
        model = Booking

        exclude = [
            "booking_id",
            "transaction_id",
            "payment_id",
            "confirmation_email_sent_at",
            "cancelled_at",
            "created_at",
            "sub_total",
            "tax_price",
            "disc_price",
            "total_amount",
            "remaining_amount",
        ]

        widgets = {
            "guest_name": forms.TextInput(attrs={
                "class": "form-control",
                "placeholder": "Enter guest name",
            }),
            "guest_email": forms.EmailInput(attrs={
                "class": "form-control",
                "placeholder": "Enter email address",
            }),
            "guest_phone": forms.TextInput(attrs={
                "class": "form-control",
                "placeholder": "Enter phone number",
            }),
            "check_in": forms.DateInput(attrs={
                "class": "form-control",
                "type": "date",
                "readonly": "readonly",
            }),
            "check_out": forms.DateInput(attrs={
                "class": "form-control",
                "type": "date",
                "readonly": "readonly",
            }),
            "special_requests": forms.Textarea(attrs={
                "class": "form-control",
                "rows": 3,
                "placeholder": "Enter special requests",
            }),
        }

    def __init__(self, *args, **kwargs):
        owner = kwargs.pop("user", None)

        super().__init__(*args, **kwargs)
        
        # Admin discount is optional
        if "admin_discount" in self.fields:
            self.fields["admin_discount"].required = False
            self.fields["admin_discount"].initial = 0

        # User selection is optional because a new user can be created.
        if "user" in self.fields:
            self.fields["user"].required = False
            self.fields["user"].queryset = User.objects.filter(
                is_staff=False,
                is_superuser=False
            ).order_by("email")

            self.fields["user"].empty_label = "Create a new guest"

            self.fields["user"].widget.attrs.update({
                "class": "form-select",
                "id": "id_user",
            })

        # Only show farmhouses belonging to this owner.
        if owner and "farmhouse" in self.fields:
            self.fields["farmhouse"].queryset = Farmhouse.objects.filter(
                user=owner
            )

        # Show active coupons belonging to this owner's farmhouses.
        if owner and "coupon_applied" in self.fields:
            owner_farmhouses = Farmhouse.objects.filter(user=owner)

            self.fields["coupon_applied"].queryset = Coupon.objects.filter(
                farmhouse__in=owner_farmhouses,
                is_active=True
            )

        # Apply Bootstrap styling to remaining fields.
        for field_name, field in self.fields.items():
            if field_name in ["user", "guest_password"]:
                continue

            if field_name in [
                "check_in",
                "check_out",
                "special_requests",
            ]:
                continue

            if isinstance(field.widget, forms.CheckboxInput):
                field.widget.attrs.update({
                    "class": "form-check-input"
                })
            elif isinstance(field.widget, forms.Select):
                field.widget.attrs.update({
                    "class": "form-select"
                })
            else:
                field.widget.attrs.update({
                    "class": "form-control"
                })

    @staticmethod
    def get_user_phone_field():
        """
        Detect the phone field on the configured User model.
        """
        possible_fields = [
            "phone_number",
            "phone",
            "mobile_number",
            "mobile",
        ]

        user_field_names = [
            field.name for field in User._meta.get_fields()
        ]

        for field_name in possible_fields:
            if field_name in user_field_names:
                return field_name

        return None

    @staticmethod
    def get_user_phone(user):
        """
        Get phone number from an existing user.
        """
        phone_field = ownerBookingForm.get_user_phone_field()

        if phone_field:
            return getattr(user, phone_field, "") or ""

        return ""

    @staticmethod
    def generate_username(email):
        """
        Generate a unique username if the User model has a username field.
        """
        base_username = slugify(email.split("@")[0]) or "guest"
        username = base_username

        while User.objects.filter(username=username).exists():
            username = f"{base_username}_{get_random_string(5).lower()}"

        return username

    def clean(self):
        cleaned_data = super().clean()
        
            # Admin discount is optional; use 0 when empty.
        cleaned_data["admin_discount"] = (
            cleaned_data.get("admin_discount") or Decimal("0.00")
        )

        selected_user = cleaned_data.get("user")

        guest_name = cleaned_data.get("guest_name")
        guest_email = cleaned_data.get("guest_email")
        guest_phone = cleaned_data.get("guest_phone")
        guest_password = cleaned_data.get("guest_password")

        # Existing user selected.
        if selected_user:
            return cleaned_data

        # No existing user selected: validate new guest details.
        if not guest_name:
            self.add_error("guest_name", "Please enter guest name.")

        if not guest_email:
            self.add_error("guest_email", "Please enter guest email.")

        if not guest_phone:
            self.add_error("guest_phone", "Please enter phone number.")

        if guest_email:
            existing_user = User.objects.filter(
                email__iexact=guest_email
            ).first()

            if existing_user:
                self.add_error(
                    "guest_email",
                    "This email already exists. Please select the existing user."
                )

        if not guest_password:
            self.add_error(
                "guest_password",
                "Please enter a password for the new user."
            )

        return cleaned_data

    def save(self, commit=True):

        with transaction.atomic():

            booking = super().save(commit=False)

            selected_user = self.cleaned_data.get("user")

            guest_name = self.cleaned_data.get("guest_name")
            guest_email = self.cleaned_data.get("guest_email")
            guest_phone = self.cleaned_data.get("guest_phone")
            guest_password = self.cleaned_data.get("guest_password")

            if selected_user:

                # Use the selected existing account.
                booking.user = selected_user

                booking.guest_name = (
                    getattr(selected_user, "username", "")
                    or guest_name
                )

                booking.guest_email = selected_user.email

                booking.guest_phone = (
                    self.get_user_phone(selected_user)
                    or guest_phone
                )

            else:

                # Create a new user account.
                username_field = User.USERNAME_FIELD

                create_kwargs = {
                    username_field: guest_email,
                }

                # Add email separately if email is not the USERNAME_FIELD.
                if username_field != "email":
                    create_kwargs["email"] = guest_email

                # Add username if the model has a username field.
                user_field_names = [
                    field.name for field in User._meta.get_fields()
                ]

                if "username" in user_field_names:
                    create_kwargs["username"] = self.generate_username(
                        guest_email
                    )

                # Add phone number if the User model has a supported phone field.
                phone_field = self.get_user_phone_field()

                if phone_field:
                    create_kwargs[phone_field] = guest_phone

                new_user = User._default_manager.create_user(
                    password=guest_password,
                    **create_kwargs
                )

                booking.user = new_user
                booking.guest_name = guest_name
                booking.guest_email = guest_email
                booking.guest_phone = guest_phone

            if commit:
                booking.save()
                self.save_m2m()

            return booking


from farmhouse.models import FarmhouseOfferPricing

class FarmhouseOfferForm(forms.ModelForm):
    class Meta:
        model = FarmhouseOfferPricing
        fields = ["farmhouse", "title", "start_date", "end_date", "price"]

        widgets = {
            "farmhouse": forms.Select(attrs={"class": "form-select"}),
            "title": forms.TextInput(attrs={
                "class": "form-control",
                "placeholder": "Enter offer title"
            }),
            "start_date": forms.HiddenInput(),   # 👈 hidden
            "end_date": forms.HiddenInput(),     # 👈 hidden
            "price": forms.NumberInput(attrs={
                "class": "form-control",
                "placeholder": "Enter price"
            }),
        }
        
        

from django import forms

from rating.models import Rating


class RatingForm(forms.ModelForm):

    class Meta:

        model = Rating

        exclude = ["created_at"]

        widgets = {

            "user": forms.Select(
                attrs={
                    "class": "form-select custom-input"
                }
            ),

            "farmhouse": forms.Select(
                attrs={
                    "class": "form-select custom-input"
                }
            ),

            "rating": forms.NumberInput(
                attrs={
                    "class": "form-control custom-input",
                    "placeholder": "Enter rating",
                    "step": "0.1",
                    "min": "1",
                    "max": "5"
                }
            ),

            "review": forms.Textarea(
                attrs={
                    "class": "form-control custom-input",
                    "placeholder": "Write review...",
                    "rows": 5
                }
            ),

            "anonymous": forms.CheckboxInput(
                attrs={
                    "class": "form-check-input"
                }
            ),

            "active": forms.CheckboxInput(
                attrs={
                    "class": "form-check-input"
                }
            ),

        }